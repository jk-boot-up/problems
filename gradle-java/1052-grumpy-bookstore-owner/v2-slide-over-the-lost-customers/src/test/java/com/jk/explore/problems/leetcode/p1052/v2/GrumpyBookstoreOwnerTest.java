package com.jk.explore.problems.leetcode.p1052.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GrumpyBookstoreOwnerTest {

    private final GrumpyBookstoreOwner solution = new GrumpyBookstoreOwner();

    @Test
    void examples() {
        assertEquals(16, solution.maxSatisfied(new int[]{1, 0, 1, 2, 1, 1, 7, 5}, new int[]{0, 1, 0, 1, 0, 1, 0, 1}, 3));
        assertEquals(1, solution.maxSatisfied(new int[]{1}, new int[]{0}, 1));
        assertEquals(9, solution.maxSatisfied(new int[]{4, 5}, new int[]{1, 1}, 2));
        assertEquals(5, solution.maxSatisfied(new int[]{4, 5}, new int[]{1, 1}, 1));
    }
}
