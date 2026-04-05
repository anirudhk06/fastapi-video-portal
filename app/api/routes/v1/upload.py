from fastapi import APIRouter


router = APIRouter()


def initialize_upload(): ...


def upload_chunks(): ...


def complete_upload(): ...


def abort_upload(): ...
