package com.jk.explore.problems.leetcode.p0130.v1;

import java.util.ArrayList;
import java.util.List;

public class SurroundedRegions {

    public void solve(char[][] board) {
        int m = board.length, n = board[0].length;
        boolean[][] seen = new boolean[m][n];
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) if (board[r][c] == 'O' && !seen[r][c]) check(board, seen, r, c);
    }

    private void check(char[][] board, boolean[][] seen, int startRow, int startColumn) {
        int m = board.length, n = board[0].length;
        List<int[]> region = new ArrayList<>(List.of(new int[]{startRow, startColumn}));
        seen[startRow][startColumn] = true;
        boolean border = false;
        for (int i = 0; i < region.size(); i++) {
            int r = region.get(i)[0], c = region.get(i)[1];
            if (r == 0 || c == 0 || r == m - 1 || c == n - 1) border = true;
            for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int a = r + d[0], b = c + d[1];
                if (a < 0 || b < 0 || a == m || b == n || board[a][b] != 'O' || seen[a][b]) continue;
                seen[a][b] = true;
                region.add(new int[]{a, b});
            }
        }
        if (!border) for (int[] cell : region) board[cell[0]][cell[1]] = 'X';
    }
}
