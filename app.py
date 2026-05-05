"""
SNMP Monitoring Flask Application
Fetches system details using SNMP and displays in UI.
"""

from flask import Flask, render_template
from pysnmp.hlapi import (
    getCmd,
    SnmpEngine,
    CommunityData,
    UdpTransportTarget,
    ContextData,
    ObjectType,
    ObjectIdentity
)

app = Flask(__name__)


def get_snmp_data():
    """
    Fetch SNMP data (Device Name and System Uptime)
    """
    data = {}

    iterator = getCmd(
        SnmpEngine(),
        CommunityData('public', mpModel=0),
        UdpTransportTarget(('localhost', 161)),
        ContextData(),
        ObjectType(ObjectIdentity('1.3.6.1.2.1.1.5.0')),
        ObjectType(ObjectIdentity('1.3.6.1.2.1.1.3.0'))
    )

    error_indication, error_status, _, var_binds = next(iterator)

    if error_indication:
        return {"Error": str(error_indication)}

    if error_status:
        return {"Error": str(error_status)}

    for var_bind in var_binds:
        oid, value = var_bind

        if str(oid) == "1.3.6.1.2.1.1.5.0":
            data["Device Name"] = str(value)

        elif str(oid) == "1.3.6.1.2.1.1.3.0":
            data["System Uptime"] = str(value)

    return data


@app.route("/")
def home():
    """Render home page"""
    return render_template("index.html")


@app.route("/snmp")
def snmp():
    """Render SNMP data page"""
    data = get_snmp_data()
    return render_template("snmp.html", data=data)


if __name__ == "__main__":
    app.run(debug=True)