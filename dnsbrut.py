import dns.resolver

res = dns.resolver.Resolver()
archive = open("/home/kali/ferraments_creting_hack/wordlist.txt", "r")
subdominios = archive.read().splitlines()

alvo = "quasarflow.dev"

for sub in subdominios:
    try:
        sub_alvo = f"{sub}.{alvo}"
        A = res.resolve(sub_alvo, 'A')
        for ip in A:
            print(f'{sub_alvo} -->', ip.to_text())
    except:
        pass