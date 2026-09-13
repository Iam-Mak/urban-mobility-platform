FROM apache/spark:4.0.1

USER root

RUN mkdir -p /home/spark && \
    chown -R spark:spark /home/spark

ENV HOME=/home/spark
ENV PYTHONPATH=/opt/spark/python:/opt/spark/python/lib/py4j-0.10.9.9-src.zip

RUN pip3 install --no-cache-dir jupyter

USER spark

WORKDIR /workspace/spark