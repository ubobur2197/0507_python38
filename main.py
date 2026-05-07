class LogManager:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        print(f"Fayl {self.filename} ochilmoqda")
        return open(self.filename, 'r')

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Fayl {self.filename} yopilmoqda")

def main():
    filename = 'example.txt'
    with LogManager(filename) as f:
        print(f.read())

class LoggingContextManager:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        print(f"Fayl {self.filename} ochilmoqda")
        return open(self.filename, 'w')

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Fayl {self.filename} yopilmoqda")

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def read_file(self):
        with LogManager(self.filename) as f:
            return f.read()

    def write_file(self, content):
        with LoggingContextManager(self.filename) as f:
            f.write(content)

class FileLogger:
    def __init__(self, filename):
        self.filename = filename

    def log(self, message):
        with LoggingContextManager(self.filename) as f:
            f.write(message + '\n')

def test_logger():
    filename = 'log.txt'
    logger = FileLogger(filename)
    logger.log('This is a log message')

def test_file_manager():
    filename = 'example.txt'
    file_manager = FileManager(filename)
    file_manager.write_file('This is a test content')
    print(file_manager.read_file())

test_logger()
test_file_manager()
main()