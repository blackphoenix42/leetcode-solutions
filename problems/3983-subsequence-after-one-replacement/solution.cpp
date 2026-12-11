#include <algorithm>
#include <string>
using namespace std;

class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int m = static_cast<int>(s.size());
        if (s.size() > t.size()) return false;

        int zero = 0, one = 0;
        for (char c : t) {
            if (one < m && s[one] == c)
                ++one;

            if (zero < m) {
                one = max(one, zero + 1);
                if (s[zero] == c)
                    ++zero;
            }

            if (one == m) return true;
        }
        return one == m;
    }
};
