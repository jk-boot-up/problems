package com.jk.explore.problems.leetcode.p1323.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class Maximum69NumberTest {

    private final Maximum69Number solution = new Maximum69Number();

    @Test
    void examples() {
        assertEquals(9969, solution.maximum69Number(9669));
        assertEquals(9999, solution.maximum69Number(9996));
        assertEquals(9999, solution.maximum69Number(9999));
        assertEquals(9, solution.maximum69Number(6));
    }
}
