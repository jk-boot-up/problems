package com.jk.explore.problems.leetcode.p1275.v1;

import java.util.*;

public class TicTacToeWinner {

    public String tictactoe(int[][] moves) {
        char[] board = "         ".toCharArray();
        for (int i = 0; i < moves.length; i++) board[3 * moves[i][0] + moves[i][1]] = i % 2 == 0 ? 'A' : 'B';
        int[][] lines = {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {0, 3, 6}, {1, 4, 7}, {2, 5, 8}, {0, 4, 8}, {2, 4, 6}};
        for (int[] l : lines)
            if (board[l[0]] != ' ' && board[l[0]] == board[l[1]] && board[l[1]] == board[l[2]]) return String.valueOf(board[l[0]]);
        return moves.length == 9 ? "Draw" : "Pending";
    }
}
