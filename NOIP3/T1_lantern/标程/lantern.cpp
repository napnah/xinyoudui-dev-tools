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
int main() {
#ifndef NOIP3_STDIO
    freopen("lantern.in", "r", stdin);
    freopen("lantern.out", "w", stdout);
#endif
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    if (!(cin >> n >> m >> k))
        return 0;
    vector<array<int, 3>> a(k);
    for (auto &v : a)
        cin >> v[0] >> v[1] >> v[2];
    vector<bool> r(n + 1), c(m + 1);
    vector<long long> ans(200001);
    long long nr = n, nc = m;
    for (int i = k - 1; i >= 0; --i) {
        auto [t, x, col] = a[i];
        if (t == 1 && !r[x]) {
            r[x] = true;
            ans[col] += nc;
            --nr;
        }
        if (t == 2 && !c[x]) {
            c[x] = true;
            ans[col] += nr;
            --nc;
        }
    }
    ans[0] += nr * nc;
    int z = 0;
    for (auto x : ans)
        z += x > 0;
    cout << z << '\n';
    for (int i = 0; i <= 200000; ++i)
        if (ans[i])
            cout << i << ' ' << ans[i] << '\n';
}
