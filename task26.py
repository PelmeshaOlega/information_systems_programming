class Request:

    def __init__(self, time: str, client_id: int, volume: int):
        self.time = time
        self.client_id = client_id
        self.volume = volume

    @staticmethod
    def read_line(line: str):
        time, client_id, volume = line.split()
        return Request(time, int(client_id), int(volume))

class RequestList:

    def __init__(self, capacity: int):

        self.capacity = capacity
        self.requests = []
        self.backups = []

    def add_request(self, request: Request):

        self.requests.append(request)

    def solve(self):

        client_totals = {}
        used_memory = 0
        self.backups = []

        for request in self.requests:

            client_id = request.client_id
            if client_id not in client_totals:
                client_totals[client_id] = 0
            client_totals[client_id] += request.volume
            if used_memory + request.volume > self.capacity:
                self.backups.append((request.time, used_memory))
                used_memory = 0
            used_memory += request.volume

        best_client = 0
        max_volume = 0

        for client_id in client_totals:
            volume = client_totals[client_id]
            if volume > max_volume:
                max_volume = volume
                best_client = client_id
            elif volume == max_volume and client_id < best_client:
                best_client = client_id
        backup_volumes = []

        for backup_time, backup_volume in self.backups:
            if backup_time < "12:00:00":
                backup_volumes.append(backup_volume)

        backup_volumes.sort(reverse=True)
        backup_sum = sum(backup_volumes[:2])
        return best_client, backup_sum


def read_file(filename: str):

    with open(filename, "r", encoding="utf-8") as file:

        n, capacity = file.readline().split()

        n = int(n)

        request_list = RequestList(int(capacity))

        for i in range(n):

            line = file.readline()

            request = Request.read_line(line)

            request_list.add_request(request)

    return request_list

request_list = read_file("test.txt")
answer1, answer2 = request_list.solve()
print(answer1, answer2)