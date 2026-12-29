package com.jk.explore.problems.leetcode.p1925.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountSquareTriplesTest {

    private final CountSquareTriples solution = new CountSquareTriples();

    @Test
    void examples() {
        assertEquals(2, solution.countTriples(5));
        assertEquals(4, solution.countTriples(10));
        assertEquals(0, solution.countTriples(4));
        assertEquals(8, solution.countTriples(15));
        assertEquals(330, solution.countTriples(250));
    }
}
