FROM python:3.12-slim AS interface
WORKDIR /build
COPY index.html producao.py ./
RUN python producao.py /interface.html

FROM python:3.12-slim
WORKDIR /app
RUN mkdir /dados && chown 10001:10001 /dados
COPY --from=interface /interface.html ./index.html
COPY servidor.py perguntas.txt qr.js LICENCA-QR.txt inicio.wav clac.wav bip.wav ./
ENV NATAL_DATA=/dados
USER 10001:10001
CMD ["python","-B","-u","servidor.py"]
