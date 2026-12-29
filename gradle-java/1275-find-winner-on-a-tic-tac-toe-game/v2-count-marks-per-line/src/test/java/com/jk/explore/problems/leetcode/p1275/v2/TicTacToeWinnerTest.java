package com.jk.explore.problems.leetcode.p1275.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TicTacToeWinnerTest {

    private final TicTacToeWinner solution = new TicTacToeWinner();

    @Test
    void examples() {
        assertEquals("A", solution.tictactoe(new int[][]{{0, 0}, {2, 0}, {1, 1}, {2, 1}, {2, 2}}));
        assertEquals("B", solution.tictactoe(new int[][]{{0, 0}, {1, 1}, {0, 1}, {0, 2}, {1, 0}, {2, 0}}));
        assertEquals("Draw", solution.tictactoe(new int[][]{{0, 0}, {1, 1}, {2, 0}, {1, 0}, {1, 2}, {2, 1}, {0, 1}, {0, 2}, {2, 2}}));
        assertEquals("Pending", solution.tictactoe(new int[][]{{0, 0}, {1, 1}}));
    }
}
