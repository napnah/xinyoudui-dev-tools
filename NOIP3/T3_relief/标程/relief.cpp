#include <cstdio>
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <set>
#include <cassert>
#include <utility>
using namespace std;
using ll = long long;
int main() {
#ifndef NOIP3_STDIO
    freopen("relief.in", "r", stdin);
    freopen("relief.out", "w", stdout);
#endif
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n, m;
        cin >> n >> m;
        vector<ll> b(n), c(n), g(n), sum(n);
        for (int i = 0; i < n; ++i) {
            ll a;
            cin >> a >> b[i];
            c[i] = max(0LL, a - b[i]);
        }
        vector<vector<int>> adj(n);
        for (int i = 0, u, v; i < m; ++i) {
            cin >> u >> v;
            --u;
            --v;
            adj[u].push_back(v);
            adj[v].push_back(u);
        }
        vector<int> p(n), sz(n, 1), ord(n), mark(n, -1);
        vector<bool> on(n);
        iota(p.begin(), p.end(), 0);
        iota(ord.begin(), ord.end(), 0);
        auto find = [&](int x) {
            while (p[x] != x) {
                p[x] = p[p[x]];
                x = p[x];
            }
            return x;
        };
        sort(ord.begin(), ord.end(), [&](int x, int y) { return pair(c[x], x) < pair(c[y], y); });
        for (int v : ord) {
            ll z = c[v], s = b[v];
            vector<int> roots;
            for (int u : adj[v])
                if (on[u]) {
                    int r = find(u);
                    if (mark[r] != v) {
                        mark[r] = v;
                        roots.push_back(r);
                        s += sum[r];
                        z = min(z, max(g[r], c[v] - sum[r]));
                    }
                }
            on[v] = true;
            int r = v;
            for (int u : roots) {
                if (sz[r] < sz[u])
                    swap(r, u);
                p[u] = r;
                sz[r] += sz[u];
            }
            sum[r] = s;
            g[r] = z;
        }
        int r = find(0);
        cout << sum[r] + g[r] << '\n';
    }
}
