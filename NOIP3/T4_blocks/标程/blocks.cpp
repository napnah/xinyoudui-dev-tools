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
struct Event {
    ll h, s;
    int sign;
    bool operator<(const Event &o) const { return h < o.h; }
};
int main() {
#ifndef NOIP3_STDIO
    freopen("block.in", "r", stdin);
    freopen("block.out", "w", stdout);
#endif
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n, q;
        cin >> n >> q;
        vector<ll> a(n), ks(q);
        ll M = 0, K = 0;
        for (ll &x : a) {
            cin >> x;
            M = max(M, x);
        }
        for (ll &x : ks) {
            cin >> x;
            K = max(K, x);
        }
        if (a[0] == M) {
            for (int i = 0; i < q; ++i)
                cout << M + ks[i] << (i + 1 == q ? '\n' : ' ');
            continue;
        }
        ll V = M + K;
        int L = 0;
        for (ll x = V; x; x /= 2)
            ++L;
        vector<ll> pre(n + 1), low(n, M + 1);
        for (int i = 0; i < n; ++i)
            pre[i + 1] = pre[i] + a[i];
        vector<vector<pair<ll, ll>>> table(L);
        for (int len = 1; len <= min(n, L); ++len) {
            vector<Event> ev;
            for (int i = len - 1; i < n; ++i) {
                low[i] = max(low[i], a[i - len + 1] * (1LL << (len - 1)) + 1);
                ll hi = i >= len ? min(V, a[i - len] * (1LL << len)) : V;
                if (low[i] <= hi) {
                    ll s = pre[i + 1] - pre[i - len + 1];
                    ev.push_back({low[i], s, 1});
                    ev.push_back({hi + 1, s, -1});
                }
            }
            sort(ev.begin(), ev.end());
            multiset<ll> st;
            ll last = -1;
            for (size_t j = 0; j < ev.size();) {
                ll h = ev[j].h;
                do {
                    if (ev[j].sign == 1)
                        st.insert(ev[j].s);
                    else {
                        auto it = st.find(ev[j].s);
                        assert(it != st.end());
                        st.erase(it);
                    }
                    ++j;
                } while (j < ev.size() && ev[j].h == h);
                ll now = st.empty() ? -1 : *st.rbegin();
                if (now != last) {
                    table[len - 1].push_back({h, now});
                    last = now;
                }
            }
        }
        vector<ll> lo(q, M), hi(q), mid(q);
        for (int i = 0; i < q; ++i)
            hi[i] = M + ks[i] + 1;
        while (true) {
            vector<int> ord;
            for (int i = 0; i < q; ++i)
                if (hi[i] - lo[i] > 1) {
                    mid[i] = (lo[i] + hi[i]) / 2;
                    ord.push_back(i);
                }
            if (ord.empty())
                break;
            sort(ord.begin(), ord.end(), [&](int i, int j) { return mid[i] < mid[j]; });
            vector<size_t> ptr(L);
            vector<ll> best(L, -1);
            for (int id : ord) {
                ll h = mid[id], x = h, f = 0;
                bool ok = false;
                for (int j = 0; j < L; ++j) {
                    while (ptr[j] < table[j].size() && table[j][ptr[j]].first <= h)
                        best[j] = table[j][ptr[j]++].second;
                    f += x;
                    x = (x + 1) / 2;
                    if (best[j] >= 0 && f - best[j] <= ks[id])
                        ok = true;
                }
                if (ok)
                    lo[id] = h;
                else
                    hi[id] = h;
            }
        }
        for (int i = 0; i < q; ++i)
            cout << lo[i] << (i + 1 == q ? '\n' : ' ');
    }
}
