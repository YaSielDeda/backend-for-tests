def check_health():
    # сюда потом можно DB, Redis, S3 checks добавить
    return {
        "db": "ok",
        "cache": "ok"
    }