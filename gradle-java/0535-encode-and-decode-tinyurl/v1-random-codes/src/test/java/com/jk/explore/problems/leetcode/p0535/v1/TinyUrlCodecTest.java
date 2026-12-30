package com.jk.explore.problems.leetcode.p0535.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class TinyUrlCodecTest {

    private final TinyUrlCodec solution = new TinyUrlCodec();

    @Test
    void examples() {
        String url = "https://leetcode.com/problems/design-tinyurl";
        assertEquals(url, solution.decode(solution.encode(url)));
        List<String> codes = new ArrayList<>();
        for (int i = 0; i < 200; i++) codes.add(solution.encode(url + "/" + i));
        for (int i = 0; i < 200; i++) assertEquals(url + "/" + i, solution.decode(codes.get(i)));
        assertEquals(200L, codes.stream().distinct().count());
    }
}
