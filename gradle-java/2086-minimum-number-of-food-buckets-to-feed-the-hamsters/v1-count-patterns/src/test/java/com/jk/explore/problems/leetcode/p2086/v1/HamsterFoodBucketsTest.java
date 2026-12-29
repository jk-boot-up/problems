package com.jk.explore.problems.leetcode.p2086.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class HamsterFoodBucketsTest {

    private final HamsterFoodBuckets solution = new HamsterFoodBuckets();

    @Test
    void examples() {
        assertEquals(2, solution.minimumBuckets("H..H"));
        assertEquals(1, solution.minimumBuckets(".H.H."));
        assertEquals(-1, solution.minimumBuckets(".HHH."));
        assertEquals(-1, solution.minimumBuckets("H"));
        assertEquals(0, solution.minimumBuckets("..."));
        assertEquals(3, solution.minimumBuckets(".HH.H.H.H.."));
    }
}
