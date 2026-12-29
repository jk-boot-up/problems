package com.jk.explore.problems.leetcode.p2038.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ColoredPiecesTest {

    private final ColoredPieces solution = new ColoredPieces();

    @Test
    void examples() {
        assertTrue(solution.winnerOfGame("AAABABB"));
        assertFalse(solution.winnerOfGame("AA"));
        assertFalse(solution.winnerOfGame("ABBBBBBBAAA"));
        assertFalse(solution.winnerOfGame("AAABBB"));
        assertTrue(solution.winnerOfGame("AAAAABBB"));
    }
}
