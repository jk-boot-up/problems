package com.jk.explore.problems.leetcode.p0417.v1;

import java.util.ArrayList;
import java.util.List;

public class PacificAtlanticWaterFlow {

    public List<List<Integer>> pacificAtlantic(int[][] heights) {
        List<List<Integer>> out = new ArrayList<>();
        for (int r = 0; r < heights.length; r++)
            for (int c = 0; c < heights[0].length; c++)
                if (flow(heights, r, c, new boolean[heights.length][heights[0].length]) == 3) out.add(List.of(r, c));
        return out;
    }

    private int flow(int[][] h, int r, int c, boolean[][] seen) {
        seen[r][c] = true;
        int oceans = r == 0 || c == 0 ? 1 : 0;
        if (r == h.length - 1 || c == h[0].length - 1) oceans |= 2;
        for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
            int a = r + d[0], b = c + d[1];
            if (a < 0 || b < 0 || a == h.length || b == h[0].length || seen[a][b] || h[a][b] > h[r][c]) continue;
            oceans |= flow(h, a, b, seen);
        }
        return oceans;
    }
}
