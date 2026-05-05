import asyncio
from pysnmp.hlapi.asyncio import *
import config

async def get_snmp_data():
    print("📡 SNMP Request Started...")
    
    object_types = [
        ObjectType(ObjectIdentity(config.SYS_NAME)),
        ObjectType(ObjectIdentity(config.SYS_UPTIME))
    ]

    transport = await UdpTransportTarget.create((config.TARGET_IP, config.PORT))

    errorIndication, errorStatus, errorIndex, varBinds = await get_cmd(
        SnmpEngine(),
        CommunityData(config.COMMUNITY),
        transport,
        ContextData(),
        *object_types
    )

    if errorIndication:
        print("❌ Error:", errorIndication)
    elif errorStatus:
        print("❌ SNMP Error:", errorStatus.prettyPrint())
    else:
        print("\n✅ SNMP Data Received:\n")
        for varBind in varBinds:
            print(f"{varBind[0]} = {varBind[1]}")

asyncio.run(get_snmp_data())