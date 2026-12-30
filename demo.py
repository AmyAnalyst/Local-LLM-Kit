from preflight import Snapshot, check


def sample():
    return Snapshot("demo", True, 2048)


if __name__ == "__main__":
    for length in [1024, 1800]:
        print(check(sample, "demo", length, 512))
