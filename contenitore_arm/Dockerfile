# Phoenician per ARM (25/12, F117 A1): la stessa ricetta di contenitore/Dockerfile, per i runner
# ubuntu-24.04-arm di GitHub. Cartella a parte perché un cambio in contenitore/ ricompila da solo
# l'immagine x64 della previsione di ogni giorno. Differenze: cartella delle librerie, voce di
# configure di WRF (3 = GNU dmpar su aarch64, la 34 è x86) e WPS, che non ha una voce aarch64.
# Phoenician: WRF 4.8.1 e WPS 4.7.0 compilati una volta con gfortran e OpenMPI.
# Il risultato sta in /opt/phoenician:
#   wrf/run/   real.exe, wrf.exe e le tabelle della fisica
#   wps/       geogrid.exe, ungrib.exe, metgrid.exe, le tabelle e le utilità
# Le corse scaricano questa immagine invece di ricompilare.

FROM ubuntu:24.04 AS base
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
        gfortran gcc g++ make m4 csh tcsh perl file git ca-certificates curl time \
        libnetcdf-dev libnetcdff-dev netcdf-bin libhdf5-dev \
        libopenmpi-dev openmpi-bin libpng-dev zlib1g-dev \
        libeccodes-tools python3 python3-numpy \
    && rm -rf /var/lib/apt/lists/*
# WRF e WPS cercano netCDF in un'unica cartella
RUN mkdir -p /opt/netcdf \
    && ln -s /usr/include /opt/netcdf/include \
    && ln -s /usr/lib/$(gcc -dumpmachine) /opt/netcdf/lib \
    && ln -s /usr/bin /opt/netcdf/bin
ENV NETCDF=/opt/netcdf

FROM base AS compila
ARG WRF_VERSIONE=v4.8.1
ARG WPS_VERSIONE=v4.7.0
WORKDIR /opt

# WRF: GNU dmpar (opzione 3 su aarch64), annidamento di base (1)
RUN git clone --depth 1 --branch ${WRF_VERSIONE} --recurse-submodules --shallow-submodules \
        https://github.com/wrf-model/WRF.git WRF
RUN cd WRF \
    && printf '3\n1\n' | ./configure > configure.log 2>&1 \
    && (./compile -j "$(nproc)" em_real > compile.log 2>&1 || true) \
    && tail -n 30 compile.log \
    && grep -iE "^[^ ]*\.f90:[0-9]+.*Error" compile.log | head -n 20 || true
RUN test -x /opt/WRF/main/wrf.exe && test -x /opt/WRF/main/real.exe

# WPS: gfortran seriale senza GRIB2 (opzione 2): le corse non usano ungrib (i file intermedi li scrive
# strumenti/intermedi.py) e così non si compila JasPer, che su aarch64 non si configura
RUN git clone --depth 1 --branch ${WPS_VERSIONE} https://github.com/wrf-model/WPS.git WPS
RUN cd WPS \
    && export WRF_DIR=/opt/WRF \
    && sed -i 's/^#ARCH    Linux x86_64, gfortran /#ARCH    Linux x86_64 aarch64, gfortran /' arch/configure.defaults \
    && printf '2\n' | ./configure > configure.log 2>&1 \
    && (./compile > compile.log 2>&1 || true) \
    && tail -n 30 compile.log
RUN test -x /opt/WPS/geogrid.exe && test -x /opt/WPS/ungrib.exe && test -x /opt/WPS/metgrid.exe

# Solo quello che serve alle corse, senza i sorgenti
RUN set -e; P=/opt/phoenician; mkdir -p $P/wrf $P/wps; \
    cp -rL /opt/WRF/run $P/wrf/run; \
    cd /opt/WPS; \
    cp -L geogrid.exe ungrib.exe metgrid.exe link_grib.csh namelist.wps $P/wps/; \
    mkdir -p $P/wps/geogrid $P/wps/metgrid $P/wps/ungrib $P/wps/util; \
    cp geogrid/GEOGRID.TBL* $P/wps/geogrid/; \
    cp metgrid/METGRID.TBL* $P/wps/metgrid/; \
    cp -r ungrib/Variable_Tables $P/wps/ungrib/; \
    for f in util/*.exe; do [ -e "$f" ] && cp -L "$f" $P/wps/util/ || true; done; \
    ( echo "WRF $(git -C /opt/WRF describe --tags)"; \
      echo "WPS $(git -C /opt/WPS describe --tags)"; \
      gfortran --version | head -n 1; \
      mpif90 --showme:version 2>&1 | head -n 1; \
      nf-config --version; \
      echo "WRF: GNU dmpar (3, aarch64), nesting di base"; uname -m; grep -m1 DESCRIPTION /opt/WRF/configure.wrf; \
      echo "WPS: gfortran seriale senza GRIB2 (aarch64)"; \
      echo "compilato il $(date -u +%Y-%m-%dT%H:%MZ)" ) > $P/VERSIONI.txt; \
    cp /opt/WRF/compile.log $P/wrf/compile.log; cp /opt/WRF/configure.wrf $P/wrf/configure.wrf; cp /opt/WPS/compile.log $P/wps/compile.log

FROM base
COPY --from=compila /opt/phoenician /opt/phoenician
COPY prova.sh /opt/phoenician/prova.sh
RUN chmod +x /opt/phoenician/prova.sh
ENV PATH=/opt/phoenician/wrf/run:/opt/phoenician/wps:$PATH
LABEL org.opencontainers.image.source="https://github.com/Phoenician-Meteo/shift-wrf" \
      org.opencontainers.image.description="Phoenician: WRF 4.8.1 e WPS 4.7.0 (gfortran, OpenMPI, arm64)" \
      org.opencontainers.image.licenses="Public-Domain"
WORKDIR /lavoro
