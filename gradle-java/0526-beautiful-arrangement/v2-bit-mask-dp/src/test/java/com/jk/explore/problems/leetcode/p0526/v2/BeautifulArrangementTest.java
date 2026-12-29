package com.jk.explore.problems.leetcode.p0526.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BeautifulArrangementTest {

    private final BeautifulArrangement solution = new BeautifulArrangement();

    @Test
    void examples() {
        assertEquals(2, solution.countArrangement(2));
        assertEquals(1, solution.countArrangement(1));
        assertEquals(3, solution.countArrangement(3));
        assertEquals(8, solution.countArrangement(4));
        assertEquals(24679, solution.countArrangement(15));
    }
}
