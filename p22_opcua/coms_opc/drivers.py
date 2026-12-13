class DriverOPCUA:
    def __init__(self, url_endpoint: str) -> None:
        self.endpoint = url_endpoint


class DriverSiemensS7(DriverOPCUA):
    def __init__(self, url_endpoint: str, rack_num: int, slot_num: int) -> None:
        super().__init__(url_endpoint)
        self.rack = rack_num
        self.slot = slot_num
