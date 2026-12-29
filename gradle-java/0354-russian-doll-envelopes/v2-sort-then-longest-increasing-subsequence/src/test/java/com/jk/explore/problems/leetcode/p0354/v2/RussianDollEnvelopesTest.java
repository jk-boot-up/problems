package com.jk.explore.problems.leetcode.p0354.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RussianDollEnvelopesTest {

    private final RussianDollEnvelopes solution = new RussianDollEnvelopes();

    @Test
    void examples() {
        assertEquals(3, solution.maxEnvelopes(new int[][]{{5, 4}, {6, 4}, {6, 7}, {2, 3}}));
        assertEquals(1, solution.maxEnvelopes(new int[][]{{1, 1}, {1, 1}, {1, 1}}));
        assertEquals(5, solution.maxEnvelopes(new int[][]{{2, 100}, {3, 200}, {4, 300}, {5, 500}, {5, 400}, {5, 250}, {6, 370}, {6, 360}, {7, 380}}));
        assertEquals(1, solution.maxEnvelopes(new int[][]{{4, 5}, {4, 6}, {4, 7}}));
    }
}
