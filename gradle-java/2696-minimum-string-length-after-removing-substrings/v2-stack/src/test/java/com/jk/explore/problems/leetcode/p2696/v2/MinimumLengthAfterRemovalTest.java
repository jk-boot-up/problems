package com.jk.explore.problems.leetcode.p2696.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumLengthAfterRemovalTest {

    private final MinimumLengthAfterRemoval solution = new MinimumLengthAfterRemoval();

    @Test
    void examples() {
        assertEquals(2, solution.minLength("ABFCACDB"));
        assertEquals(5, solution.minLength("ACBBD"));
        assertEquals(0, solution.minLength("ACDB"));
    }
}
