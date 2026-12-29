package com.jk.explore.problems.leetcode.p3507.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PairRemovalTest {

    private final PairRemoval solution = new PairRemoval();

    @Test
    void examples() {
        assertEquals(2, solution.minimumPairRemoval(new int[]{5, 2, 3, 1}));
        assertEquals(0, solution.minimumPairRemoval(new int[]{1, 2, 2}));
        assertEquals(1, solution.minimumPairRemoval(new int[]{2, 1}));
        assertEquals(0, solution.minimumPairRemoval(new int[]{7}));
        assertEquals(4, solution.minimumPairRemoval(new int[]{3, -2, 4, -5, 1}));
    }
}
