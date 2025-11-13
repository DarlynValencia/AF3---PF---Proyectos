class AppConfig:
    _instance = None

    def __init__(self):
        if AppConfig._instance is not None:
            raise Exception("Usa getInstance() para acceder a AppConfig.")
        self.storageType = "FileSystem"

    @staticmethod
    def getInstance():
        if AppConfig._instance is None:
            AppConfig._instance = AppConfig()
        return AppConfig._instance
