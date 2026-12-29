package com.jk.explore.problems.leetcode.p1461.v2;

import java.util.*;

public class AllBinaryCodes {

    public boolean hasAllCodes(String s, int k) {
        int codes = 1 << k, missing = codes, window = 0;
        if (s.length() - k + 1 < codes) return false;
        boolean[] seen = new boolean[codes];
        for (int i = 0; i < s.length(); i++) {
            window = (window << 1 | s.charAt(i) - '0') & codes - 1;
            if (i < k - 1 || seen[window]) continue;
            seen[window] = true;
            if (--missing == 0) return true;
        }
        return false;
    }
}
