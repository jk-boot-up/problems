package com.jk.explore.problems.leetcode.p2843.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SymmetricIntegersTest {

    private final SymmetricIntegers solution = new SymmetricIntegers();

    @Test
    void examples() {
        assertEquals(9, solution.countSymmetricIntegers(1, 100));
        assertEquals(4, solution.countSymmetricIntegers(1200, 1230));
        assertEquals(624, solution.countSymmetricIntegers(1, 10000));
        assertEquals(493, solution.countSymmetricIntegers(56, 7788));
    }
}
