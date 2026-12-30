package com.jk.explore.problems.leetcode.p1606.v2;

import java.util.ArrayList;
import java.util.List;
import java.util.PriorityQueue;
import java.util.TreeSet;

public class BusiestServers {

    public List<Integer> busiestServers(int k, int[] arrival, int[] load) {
        TreeSet<Integer> free = new TreeSet<>();
        for (int s = 0; s < k; s++) free.add(s);
        PriorityQueue<int[]> busy = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        int[] handled = new int[k];
        int most = 0;
        for (int i = 0; i < arrival.length; i++) {
            while (!busy.isEmpty() && busy.peek()[0] <= arrival[i]) free.add(busy.poll()[1]);
            if (free.isEmpty()) continue;
            Integer server = free.ceiling(i % k);
            if (server == null) server = free.first();
            free.remove(server);
            busy.add(new int[]{arrival[i] + load[i], server});
            most = Math.max(most, ++handled[server]);
        }
        List<Integer> out = new ArrayList<>();
        for (int s = 0; s < k; s++) if (handled[s] == most) out.add(s);
        return out;
    }
}
