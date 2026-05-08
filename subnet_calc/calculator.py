import ipaddress


def parse_input(ip: str, mask: str) -> ipaddress.IPv4Network:
    """Parse separate IP and mask strings into an IPv4Network.

    mask accepts: '24', '/24', or '255.255.255.0'
    strict=False so a host address (e.g. 192.168.1.5/24) yields 192.168.1.0/24.
    Raises ValueError with a human-readable message on bad input.
    """
    ip = ip.strip()
    mask = mask.strip().lstrip("/")

    if not ip:
        raise ValueError("IP address is required")
    if not mask:
        raise ValueError("Netmask is required")

    # Dotted-decimal → convert to prefix length
    if "." in mask:
        try:
            prefix = ipaddress.IPv4Network(f"0.0.0.0/{mask}").prefixlen
        except ValueError:
            raise ValueError(f"Invalid netmask: {mask!r}")
    else:
        try:
            prefix = int(mask)
        except ValueError:
            raise ValueError(f"Invalid netmask: {mask!r}")

    try:
        return ipaddress.IPv4Network(f"{ip}/{prefix}", strict=False)
    except ValueError as exc:
        raise ValueError(f"Invalid IP address: {ip!r}") from exc


def calc_info(network: ipaddress.IPv4Network) -> dict:
    """Return subnet details for the given network.

    For /31 and /32, Python's .hosts() follows RFC 3021 and returns both
    addresses (/31) or the single host (/32) rather than an empty iterator.
    """
    hosts = list(network.hosts())
    return {
        "network_addr": str(network.network_address),
        "broadcast": str(network.broadcast_address),
        "first_host": str(hosts[0]),
        "last_host": str(hosts[-1]),
        "prefix_len": network.prefixlen,
        "netmask": str(network.netmask),
        "num_hosts": len(hosts),
    }
