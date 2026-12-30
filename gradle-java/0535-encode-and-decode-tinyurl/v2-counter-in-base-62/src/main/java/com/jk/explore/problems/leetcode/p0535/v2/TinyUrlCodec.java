package com.jk.explore.problems.leetcode.p0535.v2;

import java.util.ArrayList;
import java.util.List;

public class TinyUrlCodec {

    private static final String SYMBOLS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
    private static final String BASE = "http://tinyurl.com/";
    private final List<String> urls = new ArrayList<>();

    public String encode(String longUrl) {
        int id = urls.size();
        urls.add(longUrl);
        StringBuilder code = new StringBuilder();
        do {
            code.append(SYMBOLS.charAt(id % 62));
            id /= 62;
        } while (id > 0);
        return BASE + code.reverse();
    }

    public String decode(String shortUrl) {
        int id = 0;
        for (int i = BASE.length(); i < shortUrl.length(); i++) id = id * 62 + SYMBOLS.indexOf(shortUrl.charAt(i));
        return urls.get(id);
    }
}
