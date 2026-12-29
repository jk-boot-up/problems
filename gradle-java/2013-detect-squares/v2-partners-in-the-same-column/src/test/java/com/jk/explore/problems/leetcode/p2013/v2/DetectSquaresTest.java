package com.jk.explore.problems.leetcode.p2013.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DetectSquaresTest {

    @Test
    void examples() {
        DetectSquares d = new DetectSquares();
        d.add(new int[]{3, 10});
        d.add(new int[]{11, 2});
        d.add(new int[]{3, 2});
        assertEquals(1, d.count(new int[]{11, 10}));
        assertEquals(0, d.count(new int[]{14, 8}));
        d.add(new int[]{11, 2});
        assertEquals(2, d.count(new int[]{11, 10}));
        d.add(new int[]{19, 2});
        d.add(new int[]{19, 10});
        assertEquals(4, d.count(new int[]{11, 10}));
        assertEquals(0, new DetectSquares().count(new int[]{0, 0}));
    }
}
