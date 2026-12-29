package com.jk.explore.problems.leetcode.p1478.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AllocateMailboxesTest {

    private final AllocateMailboxes solution = new AllocateMailboxes();

    @Test
    void examples() {
        assertEquals(5, solution.minDistance(new int[]{1, 4, 8, 10, 20}, 3));
        assertEquals(9, solution.minDistance(new int[]{2, 3, 5, 12, 18}, 2));
        assertEquals(8, solution.minDistance(new int[]{7, 4, 6, 1}, 1));
        assertEquals(0, solution.minDistance(new int[]{3, 6, 14, 10}, 4));
    }
}
