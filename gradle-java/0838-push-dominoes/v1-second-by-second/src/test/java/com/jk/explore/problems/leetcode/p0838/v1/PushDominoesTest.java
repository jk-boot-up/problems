package com.jk.explore.problems.leetcode.p0838.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PushDominoesTest {

    private final PushDominoes solution = new PushDominoes();

    @Test
    void examples() {
        assertEquals("RR.L", solution.pushDominoes("RR.L"));
        assertEquals("LL.RR.LLRRLL..", solution.pushDominoes(".L.R...LR..L.."));
        assertEquals("...", solution.pushDominoes("..."));
        assertEquals("RRR", solution.pushDominoes("R.."));
    }
}
