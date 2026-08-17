from awspa.least_privilege.generator import (
    LeastPrivilegeGenerator,
)


results = [

    {
        "action": "iam:GetUser",
        "used": True,
    },

    {
        "action": "iam:ListRoles",
        "used": True,
    },

    {
        "action": "ec2:*",
        "used": False,
    },

]

generator = LeastPrivilegeGenerator()

print()

print("=" * 70)
print("LEAST PRIVILEGE")
print("=" * 70)

actions = generator.generate(results)

for action in actions:
    print(action)

print()

stats = generator.statistics(results)

for key, value in stats.items():
    print(f"{key:<12}: {value}")
