package com.jk.explore.problems.leetcode.p1275.v2;

import java.util.*;

public class TicTacToeWinner {

    public String tictactoe(int[][] moves) {
        int[] rows = new int[3], cols = new int[3];
        int down = 0, up = 0;
        for (int i = 0; i < moves.length; i++) {
            int r = moves[i][0], c = moves[i][1], p = i % 2 == 0 ? 1 : -1;
            rows[r] += p;
            cols[c] += p;
            if (r == c) down += p;
            if (r + c == 2) up += p;
            if (rows[r] == 3 * p || cols[c] == 3 * p || down == 3 * p || up == 3 * p) return p == 1 ? "A" : "B";
        }
        return moves.length == 9 ? "Draw" : "Pending";
    }
}
