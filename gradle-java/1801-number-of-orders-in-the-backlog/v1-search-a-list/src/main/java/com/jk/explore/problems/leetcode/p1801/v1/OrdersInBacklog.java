package com.jk.explore.problems.leetcode.p1801.v1;

import java.util.ArrayList;
import java.util.List;

public class OrdersInBacklog {

    public int getNumberOfBacklogOrders(int[][] orders) {
        List<int[]> backlog = new ArrayList<>();
        for (int[] order : orders) {
            int[] o = order.clone();
            int sign = o[2] == 0 ? 1 : -1; // for sellers, compare the other way round
            while (o[1] > 0) {
                int[] best = null;
                for (int[] b : backlog)
                    if (b[2] != o[2] && sign * (o[0] - b[0]) >= 0 && (best == null || sign * (best[0] - b[0]) > 0)) best = b;
                if (best == null) break;
                int traded = Math.min(o[1], best[1]);
                o[1] -= traded;
                best[1] -= traded;
                if (best[1] == 0) backlog.remove(best);
            }
            if (o[1] > 0) backlog.add(o);
        }
        long total = 0;
        for (int[] o : backlog) total += o[1];
        return (int) (total % 1_000_000_007);
    }
}
