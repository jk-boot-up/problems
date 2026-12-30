package com.jk.explore.problems.leetcode.p1801.v2;

import java.util.PriorityQueue;

public class OrdersInBacklog {

    public int getNumberOfBacklogOrders(int[][] orders) {
        PriorityQueue<int[]> buy = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));
        PriorityQueue<int[]> sell = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        for (int[] o : orders) {
            boolean buying = o[2] == 0;
            PriorityQueue<int[]> other = buying ? sell : buy;
            int left = o[1];
            while (left > 0 && !other.isEmpty() && (buying ? other.peek()[0] <= o[0] : other.peek()[0] >= o[0])) {
                int traded = Math.min(left, other.peek()[1]);
                left -= traded;
                if ((other.peek()[1] -= traded) == 0) other.poll();
            }
            if (left > 0) (buying ? buy : sell).add(new int[]{o[0], left});
        }
        long total = 0;
        for (int[] o : buy) total += o[1];
        for (int[] o : sell) total += o[1];
        return (int) (total % 1_000_000_007);
    }
}
