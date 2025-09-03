import logging
from colorama import Fore, Style, Back

class ColoredFormatter(logging.Formatter):
    def format(self, record):
        levelname_color = {
            'DEBUG': Fore.CYAN,
            'INFO': Fore.GREEN + Style.BRIGHT,
            'WARNING': Fore.YELLOW + Style.BRIGHT,
            'ERROR': Fore.RED + Style.BRIGHT,
            'CRITICAL': Fore.RED + Back.WHITE + Style.BRIGHT,
        }
        
        # Format the timestamp and name
        timestamp = Fore.WHITE + self.formatTime(record, self.datefmt) + Style.RESET_ALL
        level = levelname_color.get(record.levelname, "") + f"[{record.levelname}]" + Style.RESET_ALL
        name = Fore.MAGENTA + record.name + Style.RESET_ALL
        
        message = super().format(record)
        # We want to keep the original message but wrap it if needed or just return as is
        return f"{timestamp} {level} {name} - {record.getMessage()}"


class CustomLogger:
    def __init__(self):
        self.log_file = 'log/simulation.log'
        self.logger = logging.getLogger('QuantIQ')
        self.logger.setLevel(logging.DEBUG)

        # File Handler
        file_handler = logging.FileHandler(self.log_file)
        file_handler.setLevel(logging.DEBUG)
        plain_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(plain_formatter)

        # Console Handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO) # Default console to INFO for cleaner UI
        colored_formatter = ColoredFormatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        console_handler.setFormatter(colored_formatter)

        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)


log = CustomLogger()
