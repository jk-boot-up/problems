package com.jk.explore.problems.leetcode.p3019.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ChangingKeysTest {

    private final ChangingKeys solution = new ChangingKeys();

    @Test
    void examples() {
        assertEquals(2, solution.countKeyChanges("aAbBcC"));
        assertEquals(0, solution.countKeyChanges("AaAaAaaA"));
        assertEquals(0, solution.countKeyChanges("x"));
    }
}
