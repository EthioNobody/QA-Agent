import time


async def log_requests(

    request,

    call_next

):

    start = time.time()

    response = await call_next(
        request
    )

    duration = round(

        time.time() - start,

        3

    )

    print(

        f"{request.method} "

        f"{request.url.path} "

        f"{duration}s"

    )

    return response