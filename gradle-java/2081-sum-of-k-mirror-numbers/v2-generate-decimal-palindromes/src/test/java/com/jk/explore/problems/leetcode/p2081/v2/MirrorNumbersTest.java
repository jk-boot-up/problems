package com.jk.explore.problems.leetcode.p2081.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MirrorNumbersTest {

    private final MirrorNumbers solution = new MirrorNumbers();

    @Test
    void examples() {
        assertEquals(25L, solution.kMirror(2, 5));
        assertEquals(499L, solution.kMirror(3, 7));
        assertEquals(20379000L, solution.kMirror(7, 17));
        assertEquals(227L, solution.kMirror(9, 9));
    }
}
