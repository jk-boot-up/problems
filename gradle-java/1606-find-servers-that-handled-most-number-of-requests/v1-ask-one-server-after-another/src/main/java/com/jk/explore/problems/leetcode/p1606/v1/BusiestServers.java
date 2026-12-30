package com.jk.explore.problems.leetcode.p1606.v1;

import java.util.ArrayList;
import java.util.List;

public class BusiestServers {

    public List<Integer> busiestServers(int k, int[] arrival, int[] load) {
        int[] freeAt = new int[k], handled = new int[k];
        int most = 0;
        for (int i = 0; i < arrival.length; i++) {
            for (int step = 0; step < k; step++) {
                int s = (i + step) % k;
                if (freeAt[s] > arrival[i]) continue;
                freeAt[s] = arrival[i] + load[i];
                most = Math.max(most, ++handled[s]);
                break;
            }
        }
        List<Integer> out = new ArrayList<>();
        for (int s = 0; s < k; s++) if (handled[s] == most) out.add(s);
        return out;
    }
}
