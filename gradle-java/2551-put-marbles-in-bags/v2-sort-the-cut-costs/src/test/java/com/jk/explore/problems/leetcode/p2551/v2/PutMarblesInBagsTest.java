package com.jk.explore.problems.leetcode.p2551.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PutMarblesInBagsTest {

    private final PutMarblesInBags solution = new PutMarblesInBags();

    @Test
    void examples() {
        assertEquals(4L, solution.putMarbles(new int[]{1, 3, 5, 1}, 2));
        assertEquals(0L, solution.putMarbles(new int[]{1, 3}, 2));
        assertEquals(0L, solution.putMarbles(new int[]{5, 6, 7}, 1));
        assertEquals(3L, solution.putMarbles(new int[]{1, 4, 2, 5, 2}, 3));
    }
}
