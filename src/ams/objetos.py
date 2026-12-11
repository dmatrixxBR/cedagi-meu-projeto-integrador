"""Acesso ao armazenamento de objetos compatível com S3."""

from __future__ import annotations

import os
from typing import Any

import boto3
from botocore.config import Config


def nome_bucket() -> str:
    return os.environ.get("OBJETOS_BUCKET", "ams")


def cliente_s3() -> Any:
    endpoint = os.environ.get("OBJETOS_URL")
    if not endpoint:
        raise RuntimeError("OBJETOS_URL ausente; configure o endpoint do armazenamento S3.")
    return boto3.client(
        "s3",
        endpoint_url=endpoint,
        aws_access_key_id=os.environ.get("OBJETOS_ACCESS_KEY"),
        aws_secret_access_key=os.environ.get("OBJETOS_SECRET_KEY"),
        region_name="us-east-1",
        config=Config(
            signature_version="s3v4",
            connect_timeout=3,
            read_timeout=3,
            retries={"max_attempts": 1},
        ),
    )


def garantir_bucket() -> str:
    cliente = cliente_s3()
    bucket = nome_bucket()
    existentes = {item["Name"] for item in cliente.list_buckets().get("Buckets", [])}
    if bucket not in existentes:
        cliente.create_bucket(Bucket=bucket)
    return bucket
