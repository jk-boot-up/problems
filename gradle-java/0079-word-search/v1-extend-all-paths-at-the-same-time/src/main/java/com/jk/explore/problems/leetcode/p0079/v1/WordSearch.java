package com.jk.explore.problems.leetcode.p0079.v1;

import java.util.ArrayList;
import java.util.List;

public class WordSearch {

    private record Path(int cell, long visited) { }

    public boolean exist(char[][] board, String word) {
        int m = board.length, n = board[0].length;
        List<Path> paths = new ArrayList<>();
        for (int i = 0; i < m * n; i++) if (board[i / n][i % n] == word.charAt(0)) paths.add(new Path(i, 1L << i));
        for (int k = 1; k < word.length(); k++) {
            List<Path> longer = new ArrayList<>();
            for (Path p : paths) {
                for (int d = 0; d < 4; d++) {
                    int r = p.cell() / n + (d - 1) % 2, c = p.cell() % n + (d - 2) % 2;
                    if (r < 0 || c < 0 || r == m || c == n || board[r][c] != word.charAt(k)) continue;
                    long bit = 1L << r * n + c;
                    if ((p.visited() & bit) == 0) longer.add(new Path(r * n + c, p.visited() | bit));
                }
            }
            paths = longer;
        }
        return !paths.isEmpty();
    }
}
