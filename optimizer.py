"""
Arayüz ile algoritma modülleri arasındaki köprü.

GUI yalnızca bu dosyadaki fonksiyonları çağırır; böylece rota hesaplama
mantığı arayüzden bağımsız olarak test edilebilir.
"""
import math
import time

import pandas as pd

import genetic_algo
import metrics
import qlearning_algo


def load_graph(node_file, edge_file):
    # qlearning_algo içindeki sürüm normalizasyon sınırlarını (MAX_DELAY vb.) da hesaplar
    return qlearning_algo.build_graph_from_csv(node_file, edge_file)


def normalize_weights(w_delay, w_rel, w_res):
    total = w_delay + w_rel + w_res
    if total <= 0:
        return 1 / 3, 1 / 3, 1 / 3
    return w_delay / total, w_rel / total, w_res / total


def run_ga(G, src, dst, demand, w_delay, w_rel, w_res):
    network = genetic_algo.Network()
    network.G = G
    ga = genetic_algo.GeneticAlgorithm(
        network, src, dst, demand,
        w_delay=w_delay, w_rel=w_rel, w_res=w_res,
    )
    return ga.run()


def run_ql(G, src, dst, demand, w_delay, w_rel, w_res):
    # qlearning_algo ağırlıkları modül düzeyinde tutar:
    # w_d = gecikme, w_r = kaynak, w_u = güvenilirlik
    qlearning_algo.w_d = w_delay
    qlearning_algo.w_r = w_res
    qlearning_algo.w_u = w_rel

    qlearning_algo.Q.clear()
    demand_df = pd.DataFrame([{"src": src, "dst": dst, "demand_mbps": demand}])
    qlearning_algo.train_q_learning(G, demand_df)
    policy = qlearning_algo.extract_policy(qlearning_algo.Q)
    return qlearning_algo.get_best_path(policy, src, dst)


def meets_bandwidth(G, path, demand):
    return all(
        G.edges[path[i], path[i + 1]]["capacity_mbps"] >= demand
        for i in range(len(path) - 1)
    )


def find_route(G, algorithm, src, dst, demand, w_delay, w_rel, w_res):
    """
    Seçilen algoritmayla rota bulur ve metrikleri döndürür.
    Rota bulunamazsa sözlükte 'error' anahtarı olur.
    """
    if src == dst:
        return {"error": "Kaynak ve hedef aynı olamaz."}

    w_delay, w_rel, w_res = normalize_weights(w_delay, w_rel, w_res)

    start = time.perf_counter()
    if algorithm == "GA":
        path = run_ga(G, src, dst, demand, w_delay, w_rel, w_res)
    else:
        path = run_ql(G, src, dst, demand, w_delay, w_rel, w_res)
    elapsed = time.perf_counter() - start

    if not path or path[0] != src or path[-1] != dst or not metrics.is_valid_path(G, path):
        return {"error": "Uygun rota bulunamadı.", "elapsed_s": elapsed}
    if not meets_bandwidth(G, path, demand):
        return {"error": f"{demand:g} Mbps talebini karşılayan rota bulunamadı.", "elapsed_s": elapsed}

    return {
        "path": path,
        "delay_ms": metrics.total_delay(G, path),
        "reliability": math.exp(-metrics.reliability_cost(G, path)),
        "resource_cost": metrics.resource_cost(G, path),
        "total_cost": metrics.total_cost(G, path, w_delay, w_rel, w_res),
        "elapsed_s": elapsed,
    }
