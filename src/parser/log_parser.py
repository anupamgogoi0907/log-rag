class LogParser:

    def parse_line(self, line):
        parts = line.strip().split(" ", 4)

        timestamp = parts[0] + " " + parts[1]
        level = parts[2]
        application = parts[3]
        message = parts[4].removeprefix("- ")

        return {
            "timestamp": timestamp,
            "level": level,
            "application": application,
            "message": message
        }

    def parse_file(self, file_path):
        logs = []
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    parsed_log = self.parse_line(line)
                    logs.append(parsed_log)
        return logs
