package com.jk.explore.problems.leetcode.p2145.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class HiddenSequencesTest {

    private final HiddenSequences solution = new HiddenSequences();

    @Test
    void examples() {
        assertEquals(2, solution.numberOfArrays(new int[]{1, -3, 4}, 1, 6));
        assertEquals(4, solution.numberOfArrays(new int[]{3, -4, 5, 1, -2}, -4, 5));
        assertEquals(0, solution.numberOfArrays(new int[]{4, -7, 2}, 3, 6));
    }
}
