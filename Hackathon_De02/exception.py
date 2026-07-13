from fastapi import FastAPI, status, HTTPException
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from respond import StandartRespond
from typing import cast, Any

def handler_exception(app:FastAPI):
    @app.exception_handler(HTTPException)
    def http_handler_exception(exc:HTTPException):
        if isinstance(exc.detail, dict):
            
            detail = cast(dict[str, Any], exc.detail)
            message = detail["message"]
            error = detail["error"]
        else:
            message = exc.detail
            error = "Lỗi !"
        return JSONResponse(
            status_code= exc.status_code,
                content=StandartRespond(
                    status_code=exc.status_code,
                    message=message,
                    error= error,
                    data=None
                ).model_dump()
        )