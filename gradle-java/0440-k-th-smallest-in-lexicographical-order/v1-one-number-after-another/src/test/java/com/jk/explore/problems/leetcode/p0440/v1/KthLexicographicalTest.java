package com.jk.explore.problems.leetcode.p0440.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class KthLexicographicalTest {

    private final KthLexicographical solution = new KthLexicographical();

    @Test
    void examples() {
        assertEquals(10, solution.findKthNumber(13, 2));
        assertEquals(1, solution.findKthNumber(1, 1));
        assertEquals(9, solution.findKthNumber(13, 13));
        assertEquals(999999999, solution.findKthNumber(1000000000, 1000000000));
        assertEquals(17, solution.findKthNumber(100, 10));
    }
}
