package com.jk.explore.problems.leetcode.p1329.v1;

import java.util.ArrayList;
import java.util.List;
import java.util.PriorityQueue;

public class DiagonalSort {

    public int[][] diagonalSort(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        List<PriorityQueue<Integer>> heaps = new ArrayList<>();
        for (int d = 0; d < m + n; d++) heaps.add(new PriorityQueue<>());
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) heaps.get(r - c + n).add(mat[r][c]);
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) mat[r][c] = heaps.get(r - c + n).poll();
        return mat;
    }
}
