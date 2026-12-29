package com.jk.explore.problems.leetcode.p1281.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ProductMinusSumTest {

    private final ProductMinusSum solution = new ProductMinusSum();

    @Test
    void examples() {
        assertEquals(15, solution.subtractProductAndSum(234));
        assertEquals(21, solution.subtractProductAndSum(4421));
        assertEquals(0, solution.subtractProductAndSum(7));
        assertEquals(-1, solution.subtractProductAndSum(100000));
    }
}
