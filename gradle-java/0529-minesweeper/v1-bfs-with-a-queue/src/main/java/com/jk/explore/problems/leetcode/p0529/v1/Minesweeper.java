package com.jk.explore.problems.leetcode.p0529.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class Minesweeper {

    public char[][] updateBoard(char[][] board, int[] click) {
        if (board[click[0]][click[1]] == 'M') {
            board[click[0]][click[1]] = 'X';
            return board;
        }
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(click);
        board[click[0]][click[1]] = 'B';
        while (!queue.isEmpty()) {
            int[] q = queue.poll();
            int mines = 0;
            List<int[]> hidden = new ArrayList<>();
            for (int r = Math.max(0, q[0] - 1); r <= Math.min(q[0] + 1, board.length - 1); r++) {
                for (int c = Math.max(0, q[1] - 1); c <= Math.min(q[1] + 1, board[0].length - 1); c++) {
                    if (board[r][c] == 'M') mines++;
                    if (board[r][c] == 'E') hidden.add(new int[]{r, c});
                }
            }
            if (mines > 0) board[q[0]][q[1]] = (char) ('0' + mines);
            else for (int[] h : hidden) {
                board[h[0]][h[1]] = 'B';
                queue.add(h);
            }
        }
        return board;
    }
}
