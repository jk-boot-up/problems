package com.jk.explore.problems.leetcode.p2954.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class InfectionSequencesTest {

    private final InfectionSequences solution = new InfectionSequences();

    @Test
    void examples() {
        assertEquals(4, solution.numberOfSequence(5, new int[]{0, 4}));
        assertEquals(3, solution.numberOfSequence(4, new int[]{1}));
        assertEquals(1, solution.numberOfSequence(3, new int[]{0}));
        assertEquals(60, solution.numberOfSequence(7, new int[]{1, 4}));
    }
}
