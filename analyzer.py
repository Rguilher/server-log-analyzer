import sys
from pathlib import Path
from collections import Counter


def log_process(path):
    ip_counter = Counter()
    total_err = 0
    total_requests = 0

    with open(path, mode='r', encoding=None) as input_file:
        for line in input_file:
            chunks = line.strip().split(' ')
        
            if len(chunks) < 9:
                continue

            ip = chunks[0]
            status_code = chunks[8]

            ip_counter[ip] += 1

            total_requests += 1

            if status_code.startswith('4') or status_code.startswith('5'):
                total_err += 1
        
    top_3_requested_ip = ip_counter.most_common(3)
    return top_3_requested_ip, total_err, total_requests


def report_generator(top_3_requested_ip, total_err, total_requests):
    if total_requests == 0:
        return "No valid request in input log"

    error_rate = (total_err / total_requests) * 100
    report = [
        "========================================",
        "      RELATÓRIO DE ANÁLISE DE LOGS",
        "========================================",
        f"Total de Requisições: {total_requests}",
        f"Taxa de Erro (4xx e 5xx): {error_rate:.2f}%\n",
        "Top IPs com mais requisições:"
    ]

    for i, (ip, count) in enumerate(top_3_requested_ip, start=1):
        report.append(f"{i}. {ip} - {count} requisições")

    report.append("========================================")
    return "\n".join(report)


def verify_args(args):
    return len(args) < 2

def main():
    if len(sys.argv) < 2:
        print("Erro: Forneça o caminho do arquivo de log.")
        print("Uso correto: python3 analisador.py <caminho_do_arquivo>")
        sys.exit(1)
    path = Path(sys.argv[1])

    if not path.exists():
        print(f"Erro: O arquivo '{path}' não foi encontrado na sua máquina.")
        sys.exit(1)
    top_3_requested_ip, total_err, total_requests = log_process(path)
    print(report_generator(top_3_requested_ip, total_err, total_requests))

if __name__ == "__main__":
    main()

