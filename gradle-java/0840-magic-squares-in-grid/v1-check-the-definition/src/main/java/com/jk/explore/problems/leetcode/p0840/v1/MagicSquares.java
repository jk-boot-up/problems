package com.jk.explore.problems.leetcode.p0840.v1;

import java.util.*;

public class MagicSquares {

    public int numMagicSquaresInside(int[][] grid) {
        int count = 0;
        for (int r = 0; r + 2 < grid.length; r++)
            for (int c = 0; c + 2 < grid[0].length; c++) if (isMagic(grid, r, c)) count++;
        return count;
    }

    private boolean isMagic(int[][] g, int r, int c) {
        int seen = 0, diagonal = 0, other = 0;
        for (int i = 0; i < 3; i++) {
            int row = 0, column = 0;
            for (int j = 0; j < 3; j++) {
                seen |= 1 << g[r + i][c + j];
                row += g[r + i][c + j];
                column += g[r + j][c + i];
            }
            if (row != 15 || column != 15) return false;
            diagonal += g[r + i][c + i];
            other += g[r + i][c + 2 - i];
        }
        return seen == 0b1111111110 && diagonal == 15 && other == 15;
    }
}
