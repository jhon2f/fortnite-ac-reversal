# Devirtualized pseudocode — chain driver_1403fa79d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fa79d` |
| seed | `0x4c9473cd8058a021` |
| insns_emulated | `4000` |
| expected_insns | `1575` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df83f5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1463 |
| raw mem_writes | 6241 |
| stmts after lifting | 7704 |
| constant-only writes before fold | 6819 |
| constant-only writes after fold  | 6819 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 6128 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x1403342a0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df83f7
```

## CSE common sub-expressions

```
    t1 = (v3023 + v2049)
    t2 = (v7938 >> 0x36)
    t3 = (v7928 * v7947)
    t4 = (v7953 >> 0x36)
    t5 = zext<?>(v7962)
    t6 = (v7989 >> 0x1b)
    t7 = zext<?>(v8000)
    t8 = zext<?>(v8003)
    t9 = (v8011 >> 0x1b)
   t10 = zext<?>(v8020)
   t11 = zext<?>(v8023)
   t12 = zext<?>(v8031)
   t13 = zext<?>(v8036)
   t14 = concat(0x0, (((~(v8053) & ~(v8057)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v8061)
   t16 = zext<?>(v8070)
   t17 = zext<?>(v8081)
   t18 = concat(0x0, (((~(v8098) & ~(v8102)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((v8118 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v8122)
   t21 = zext<?>(v8130)
   t22 = zext<?>(v8138)
   t23 = zext<?>(v8147)
   t24 = zext<?>(v8156)
   t25 = zext<?>(v8165)
   t26 = concat(0x0, (((~(v8182) & ~(v8186)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v8190)
   t28 = zext<?>(v8193)
   t29 = zext<?>(v8201)
   t30 = concat(extract<63:8>(v8082), (((~(v8211) & ~(v8215)) == 1) ? 0x1 : 0x0))
   t31 = (v8228 + v7947)
   t32 = (v8230 + v8221)
   t33 = (v8034 >> 0x3f)
   t34 = (v8238 >> 0x3f)
   t35 = zext<?>(v8260)
   t36 = zext<?>(v8263)
   t37 = (v8071 << 0x1b)
   t38 = (v8037 | v8271)
   t39 = (v8285 & v8278)
   t40 = concat(0x0, ((((~(v8182) & ~(v8186)) == 1) ? 0x1 : 0x0) | (((~(v8211) & ~(v8215)) == 1) ? 0x1 : 0x0)))
   t41 = zext<?>(v8302)
   t42 = zext<?>(v8305)
   t43 = zext<?>(v8308)
   t44 = (v8139 << 0x36)
   t45 = (v8287 | v8316)
   t46 = zext<?>(v8330)
   t47 = zext<?>(v8338)
   t48 = zext<?>(v8346)
   t49 = concat(extract<63:8>(v8347), (extract<7:0>(v8246) ^ extract<7:0>(v8338)))
   t50 = concat(extract<63:8>(v8347), ((extract<7:0>(v8246) ^ extract<7:0>(v8338)) & extract<7:0>(v8263)))
   t51 = (v8365 ^ v8363)
   t52 = (v8367 * v8363)
   t53 = (v8378 >> 0x3c)
   t54 = (v8387 >> 0x20)
   t55 = (v8389 >> (zext<64>(extract<7:0>(v8380)) & 0x3f))
   t56 = concat(extract<63:8>(v8347), (((extract<7:0>(v8246) ^ extract<7:0>(v8338)) & extract<7:0>(v8263)) ^ extract<7:0>(v8338)))
   t57 = (v8396 ^ v8374)
   t58 = (v8410 * v8363)
   t59 = (v8423 ^ v8421)
   t60 = (v8425 * v8421)
   t61 = (v8436 >> 0x3c)
   t62 = (v8445 >> 0x20)
   t63 = (v8447 >> (zext<64>(extract<7:0>(v8438)) & 0x3f))
   t64 = (v8454 ^ v8432)
   t65 = (v8461 * v8421)
   t66 = (v8468 ^ v8417)
   t67 = (v8479 ^ v8472)
   t68 = (v8490 ^ v8488)
   t69 = (v8492 * v8488)
   t70 = (v8503 >> 0x3c)
   t71 = (v8512 >> 0x20)
   t72 = (v8514 >> (zext<64>(extract<7:0>(v8505)) & 0x3f))
   t73 = (v8521 ^ v8499)
   t74 = (v8528 * v8488)
   t75 = (v8535 ^ v8417)
   t76 = (v8546 ^ v8539)
   t77 = (v8323 ^ v8555)
   t78 = (v8557 * v8555)
   t79 = (v8568 >> 0x3c)
   t80 = (v8577 >> 0x20)
   t81 = (v8579 >> (zext<64>(extract<7:0>(v8570)) & 0x3f))
   t82 = (v8548 | v8481)
   t83 = (v8586 ^ v8564)
   t84 = (v8600 * v8555)
   t85 = (v8607 ^ v8417)
   t86 = (v8618 ^ v8611)
   t87 = (v8620 | v8593)
   t88 = concat(extract<63:8>(v8347), ~((((extract<7:0>(v8246) ^ extract<7:0>(v8338)) & extract<7:0>(v8263)) ^ extract<7:0>(v8338))))
   t89 = concat(extract<63:8>(v8627), ((v8632 == 0) ? 0x1 : 0x0))
   t90 = concat(extract<63:8>(v8627), (((v8632 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v8246) ^ extract<7:0>(v8338)) & extract<7:0>(v8263)) ^ extract<7:0>(v8338)))))
   t91 = concat(extract<63:8>(v8246), (extract<7:0>(v8246) ^ (((v8632 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v8246) ^ extract<7:0>(v8338)) & extract<7:0>(v8263)) ^ extract<7:0>(v8338))))))
   t92 = concat(extract<63:8>(v8246), ((extract<7:0>(v8246) ^ (((v8632 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v8246) ^ extract<7:0>(v8338)) & extract<7:0>(v8263)) ^ extract<7:0>(v8338))))) & extract<7:0>(v8263)))
   t93 = concat(extract<63:8>(v8246), (((extract<7:0>(v8246) ^ (((v8632 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v8246) ^ extract<7:0>(v8338)) & extract<7:0>(v8263)) ^ extract<7:0>(v8338))))) & extract<7:0>(v8263)) ^ (((v8632 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v8246) ^ extract<7:0>(v8338)) & extract<7:0>(v8263)) ^ extract<7:0>(v8338))))))
   t94 = zext<?>(v8667)
   t95 = (v8731 ^ v8727)
   t96 = (v8733 * v8727)
   t97 = (v8744 >> 0x3c)
   t98 = (v8753 >> 0x20)
   t99 = (v8755 >> (zext<64>(extract<7:0>(v8746)) & 0x3f))
  t100 = (v8762 ^ v8740)
  t101 = (v8778 ^ v8776)
  t102 = (v8780 * v8776)
  t103 = (v8791 >> 0x3c)
  t104 = (v8800 >> 0x20)
  t105 = (v8802 >> (zext<64>(extract<7:0>(v8793)) & 0x3f))
  t106 = (v8769 * v8727)
  t107 = (v8809 ^ v8787)
  t108 = (v8820 * v8776)
  t109 = (v8827 ^ v8816)
  t110 = (v8840 ^ v8838)
  t111 = (v8842 * v8838)
  t112 = (v8853 >> 0x3c)
  t113 = (v8862 >> 0x20)
  t114 = (v8864 >> (zext<64>(extract<7:0>(v8855)) & 0x3f))
  t115 = (v8878 ^ v8831)
  t116 = (v8871 ^ v8849)
  t117 = (v8887 * v8838)
  t118 = (v8894 ^ v8816)
  t119 = (v8905 ^ v8898)
  t120 = (v8907 | v8880)
  t121 = concat(0x0, ((v8959 == 1) ? 0x1 : 0x0))
  t122 = (v8972 ^ v8970)
  t123 = (v8974 * v8970)
  t124 = (v8985 >> 0x3c)
  t125 = (v8994 >> 0x20)
  t126 = (v8996 >> (zext<64>(extract<7:0>(v8987)) & 0x3f))
  t127 = (v9003 ^ v8981)
  t128 = (v9010 * v8970)
  t129 = (v9017 ^ v8816)
  t130 = concat(0x0, ((v9043 == 1) ? 0x1 : 0x0))
  t131 = (v9049 ^ v9047)
  t132 = (v9051 * v9047)
  t133 = (v9062 >> 0x3c)
  t134 = (v9071 >> 0x20)
  t135 = (v9073 >> (zext<64>(extract<7:0>(v9064)) & 0x3f))
  t136 = (v9080 ^ v9058)
  t137 = (v9096 * v9047)
  t138 = (v9103 ^ v8816)
  t139 = (v9130 + v9122)
  t140 = (v9709 + v9761)
  t141 = (v9780 * v9761)
  t142 = (v9782 + v9709)
  t143 = (v10063 * v9761)
  t144 = (v10065 + v9709)
  t145 = (v10195 * v3083)
  t146 = (v10197 + v10201)
  t147 = concat(extract<63:8>(v10211), (v8666 ^ 0x1))
  t148 = zext<?>(v10221)
  t149 = (v10235 | v10222)
  t150 = (v10237 * v10203)
  t151 = (v10581 * v3096)
  t152 = (v10705 * v10707)
  t153 = (v10713 * v10707)
  t154 = (v10715 - v10244)
  t155 = (v10719 + v10727)
  t156 = (v10244 + v10709)
  t157 = (v10745 + v10737)
  t158 = (v10659 | v10222)
  t159 = (v10959 * v10952)
  t160 = (v10965 + v10961)
  t161 = (v10967 * v3122)
  t162 = (v10994 + v10990)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v3025)
  t248 = extract<55:48>(v3025)
  t249 = extract<47:40>(v3025)
  t250 = extract<39:32>(v3025)
  t251 = extract<31:24>(v3025)
  t252 = extract<23:16>(v3025)
  t253 = extract<15:8>(v3025)
  t254 = extract<63:56>(v3057)
  t255 = extract<55:48>(v3057)
  t256 = extract<47:40>(v3057)
  t257 = extract<39:32>(v3057)
  t258 = extract<31:24>(v3057)
  t259 = extract<23:16>(v3057)
  t260 = extract<15:8>(v3057)
  t261 = extract<63:56>(v3083)
  t262 = extract<55:48>(v3083)
  t263 = extract<47:40>(v3083)
  t264 = extract<39:32>(v3083)
  t265 = extract<31:24>(v3083)
  t266 = extract<23:16>(v3083)
  t267 = extract<15:8>(v3083)
  t268 = extract<63:56>(v3096)
  t269 = extract<55:48>(v3096)
  t270 = extract<47:40>(v3096)
  t271 = extract<39:32>(v3096)
  t272 = extract<31:24>(v3096)
  t273 = extract<23:16>(v3096)
  t274 = extract<15:8>(v3096)
  t275 = extract<63:56>(v3122)
  t276 = extract<55:48>(v3122)
  t277 = extract<47:40>(v3122)
  t278 = extract<39:32>(v3122)
  t279 = extract<31:24>(v3122)
  t280 = extract<23:16>(v3122)
  t281 = extract<15:8>(v3122)
  t282 = (extract<31:0>(v7955) + extract<31:0>(v7940))
  t283 = extract<31:0>(v7991)
  t284 = (v8000 & 0x7ffffff)
  t285 = extract<31:0>(v7936)
  t286 = (v8020 & 0x7ffffff)
  t287 = extract<31:0>((v7949 + v7936))
  t288 = (v8031 & 0x7ffffff)
  t289 = (v8023 - v8036)
  t290 = (extract<31:0>(v8013) + extract<31:0>(v8059))
  t291 = (extract<31:0>(v7991) + v8061)
  t292 = (v8070 & 0x7ffffff)
  t293 = (v8003 - v8081)
  t294 = (v8061 & 0x7ffffff)
  t295 = (extract<31:0>(v8120) & extract<31:0>(v8059))
  t296 = (v8122 | extract<31:0>(v8104))
  t297 = (v8130 + v7962)
  t298 = (extract<31:0>(v7949) + extract<31:0>(v8034))
  t299 = (v8147 + 0x7fffff8)
  t300 = (v8156 & 0x7ffffff)
  t301 = (v8036 - v8165)
  t302 = extract<31:0>((v8188 + v8071))
  t303 = (v8190 - 0x1)
  t304 = (v8193 & 0x7ffffff)
  t305 = (v8081 - v8201)
  t306 = extract<31:0>(v8246)
  t307 = (v8260 ^ extract<31:0>(v8253))
  t308 = ((((~(v8182) & ~(v8186)) == 1) ? 0x1 : 0x0) | (((~(v8211) & ~(v8215)) == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v8301)
  t310 = extract<31:0>((v8303 + v8139))
  t311 = (v8305 - 0x1)
  t312 = (v8308 >> 0x9)
  t313 = (v8330 & 0x1)
  t314 = (((extract<7:0>(v8246) ^ (((v8632 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v8246) ^ extract<7:0>(v8338)) & extract<7:0>(v8263)) ^ extract<7:0>(v8338))))) & extract<7:0>(v8263)) ^ (((v8632 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v8246) ^ extract<7:0>(v8338)) & extract<7:0>(v8263)) ^ extract<7:0>(v8338)))))
  t315 = zext<?>(v8666)
  t316 = extract<31:24>(v8667)
  t317 = extract<23:16>(v8667)
  t318 = extract<15:8>(v8667)
  t319 = (v9021 - v9028)
  t320 = (v8666 ^ 0x1)
  t321 = zext<?>(v10220)
  t322 = extract<63:56>(v10222)
  t323 = extract<55:48>(v10222)
  t324 = extract<47:40>(v10222)
  t325 = extract<39:32>(v10222)
  t326 = extract<31:24>(v10221)
  t327 = extract<23:16>(v10221)
  t328 = extract<15:8>(v10221)
  t329 = extract<63:56>(v10759)
  t330 = extract<55:48>(v10759)
  t331 = extract<47:40>(v10759)
  t332 = extract<39:32>(v10759)
  t333 = extract<31:24>(v10759)
  t334 = extract<23:16>(v10759)
  t335 = extract<15:8>(v10759)
  t336 = extract<63:56>(v10839)
  t337 = extract<55:48>(v10839)
  t338 = extract<47:40>(v10839)
  t339 = extract<39:32>(v10839)
  t340 = extract<31:24>(v10839)
  t341 = extract<23:16>(v10839)
  t342 = extract<15:8>(v10839)
  t343 = extract<63:56>(v10975)
  t344 = extract<55:48>(v10975)
  t345 = extract<47:40>(v10975)
  t346 = extract<39:32>(v10975)
  t347 = extract<31:24>(v10975)
  t348 = extract<23:16>(v10975)
  t349 = extract<15:8>(v10975)
  t350 = extract<63:56>(v10996)
  t351 = extract<55:48>(v10996)
  t352 = extract<47:40>(v10996)
  t353 = extract<39:32>(v10996)
  t354 = extract<31:24>(v10996)
  t355 = extract<23:16>(v10996)
  t356 = extract<15:8>(v10996)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14022a413: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ce76fe: mov rbp, rsp
    rbp = v2770;

    // 0x141ce7708: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141ce7710: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141ce7750: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141ce77e5: add rdx, qword ptr [r12 + 0x128]
    rdx = v3000;

    // 0x141ce77fe: add rdx, qword ptr [r12 + 0x170]
    rdx = t1;

    // 0x141ce780d: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141ce7818: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141ce7830: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141ce783f: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141ce784e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141ce785a: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141ce78b9: mov r11, qword ptr [rcx + r13]
    r11 = v2979;

    // 0x141ce78c7: mov rsi, r11
    rsi = v3225;

    // 0x141ce78d1: mov rcx, rsi
    rcx = v3238;

    // 0x141ce78d8: mov rdx, rsi
    rdx = v3238;

    // 0x141ce78ef: mov r8, r11
    r8 = v3225;

    // 0x141ce78f9: mov rcx, r8
    rcx = v3285;

    // 0x141ce7900: mov rbx, r8
    rbx = v3285;

    // 0x141ce7934: mov rsi, r11
    rsi = v3225;

    // 0x141ce793e: mov rcx, rsi
    rcx = v3366;

    // 0x141ce7945: mov r8, rsi
    r8 = v3366;

    // 0x141ce797f: mov rsi, r11
    rsi = v3225;

    // 0x141ce7989: mov rcx, rsi
    rcx = v3456;

    // 0x141ce7990: mov r8, rsi
    r8 = v3456;

    // 0x141ce79df: mov r8, rdx
    r8 = v3563;

    // 0x141ce79e6: add rax, r9
    rax = v3553;

    // 0x141ce7a2e: add rdx, rsi
    rdx = v3664;

    // 0x141ce7a39: mov rcx, qword ptr [rax + r13]
    rcx = v2979;

    // 0x141ce7a53: mov rax, rcx
    rax = v3699;

    // 0x141ce7a5e: mov r14, r11
    r14 = v3225;

    // 0x141ce7a68: mov rax, rcx
    rax = v3699;

    // 0x141ce7a6f: mov r10, r11
    r10 = v3225;

    // 0x141ce7a7f: mov r9, r11
    r9 = v3225;

    // 0x141ce7b55: or r15, rcx
    r15 = v4185;

    // 0x141ce7b69: or r12, rax
    r12 = v4208;

    // 0x141ce7b79: mov rcx, rdx
    rcx = v4243;

    // 0x141ce7b80: mov rax, r12
    rax = v4215;

    // 0x141ce7b83: btr rax, 0x3f
    rax = v4254;

    // 0x141ce7b88: or rax, rcx
    rax = v4247;

    // 0x141ce7b95: mov r8, rax
    r8 = v4259;

    // 0x141ce7b98: xor r8, rdi
    r8 = v4266;

    // 0x141ce7b9f: mov rcx, r8
    rcx = v4277;

    // 0x141ce7ba6: mov rsi, r8
    rsi = v4277;

    // 0x141ce7bc1: mov r8, rax
    r8 = v4259;

    // 0x141ce7bc4: xor r8, rdi
    r8 = v4317;

    // 0x141ce7bcb: mov rcx, r8
    rcx = v4328;

    // 0x141ce7bd2: mov r9, r8
    r9 = v4328;

    // 0x141ce7bfd: mov r9, rax
    r9 = v4259;

    // 0x141ce7c00: xor r9, r8
    r9 = v4384;

    // 0x141ce7c07: mov rcx, r9
    rcx = v4395;

    // 0x141ce7c0e: mov r10, r9
    r10 = v4395;

    // 0x141ce7c39: xor rax, r9
    rax = v4451;

    // 0x141ce7c40: mov rcx, rax
    rcx = v4460;

    // 0x141ce7c47: mov r10, rax
    r10 = v4460;

    // 0x141ce7c51: or r8, rdi
    r8 = v4377;

    // 0x141ce7c6b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3736;

    // 0x141ce7c7a: or rax, r8
    rax = v4489;

    // 0x141ce7c84: mov rax, rsi
    rax = v4523;

    // 0x141ce7c8c: mov r9, rax
    r9 = v4575;

    // 0x141ce7c94: mov rsi, r12
    rsi = v4215;

    // 0x141ce7ca8: mov rdi, rcx
    rdi = v4609;

    // 0x141ce7cb6: add rdi, rax
    rdi = v4622;

    // 0x141ce7cc0: mov r8, rax
    r8 = v4634;

    // 0x141ce7cc7: add r8, rdi
    r8 = v4626;

    // 0x141ce7ce7: add r14, rdi
    r14 = v4677;

    // 0x141ce7cea: mov r10, r14
    r10 = v4692;

    // 0x141ce7ced: add r14, r8
    r14 = v4647;

    // 0x141ce7d20: mov r12, r15
    r12 = v4780;

    // 0x141ce7d37: add rax, rdi
    rax = v4798;

    // 0x141ce7d3a: mov r8, rax
    r8 = v4809;

    // 0x141ce7d55: add rcx, rax
    rcx = v4809;

    // 0x141ce7d6e: mov r9, rax
    r9 = v4885;

    // 0x141ce7d7c: mov rbx, r10
    rbx = v4898;

    // 0x141ce7d8c: mov r13, rdx
    r13 = v4927;

    // 0x141ce7daa: add rcx, r9
    rcx = v4891;

    // 0x141ce7dad: add rcx, rbx
    rcx = v4904;

    // 0x141ce7db0: mov rdx, rcx
    rdx = v4974;

    // 0x141ce7dc4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4655;

    // 0x141ce7de6: add r9, rsi
    r9 = v4826;

    // 0x141ce7de9: mov r12, rsi
    r12 = v4826;

    // 0x141ce7dec: mov rax, r9
    rax = v5049;

    // 0x141ce7dfb: add r9, rbx
    r9 = v4904;

    // 0x141ce7e28: or r14, rdi
    r14 = v5002;

    // 0x141ce7e2b: add r14, r15
    r14 = v5132;

    // 0x141ce7e2e: mov r8, qword ptr [rbp - 0x58]
    r8 = v4755;

    // 0x141ce7e40: add r14, rax
    r14 = v5126;

    // 0x141ce7e43: add r10, qword ptr [rbp - 0x50]
    r10 = v5024;

    // 0x141ce7e47: add r10, r14
    r10 = v5169;

    // 0x141ce7ea3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3716;

    // 0x141ce7ec5: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3701;

    // 0x141ce7eda: mov r10, qword ptr [rbp - 0x68]
    r10 = v2794;

    // 0x141ce7ee1: mov r15, qword ptr [rbp - 0x28]
    r15 = v3617;

    // 0x141ce7ee5: mov rcx, r15
    rcx = v5439;

    // 0x141ce7ef8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3146;

    // 0x141ce7f0c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3563;

    // 0x141ce7f14: add rcx, rdx
    rcx = v5473;

    // 0x141ce7f17: mov r8, qword ptr [rbp - 0x40]
    r8 = v2914;

    // 0x141ce7f60: mov rcx, r15
    rcx = v5439;

    // 0x141ce7f87: add rcx, rdx
    rcx = v5599;

    // 0x141ce7fa1: mov rcx, r15
    rcx = v5439;

    // 0x141ce7fc8: add rcx, rdx
    rcx = v5681;

    // 0x141ce7fe2: mov rcx, r15
    rcx = v5439;

    // 0x141ce8009: add rcx, rdx
    rcx = v5763;

    // 0x141ce8023: mov rcx, r15
    rcx = v5439;

    // 0x141ce804a: add rcx, rdx
    rcx = v5845;

    // 0x141ce8064: mov rcx, r15
    rcx = v5439;

    // 0x141ce808b: add rcx, rdx
    rcx = v5927;

    // 0x141ce80a5: mov rcx, r15
    rcx = v5439;

    // 0x141ce80c2: mov r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x141ce80d0: mov rax, r14
    rax = v6011;

    // 0x141ce80d6: add rax, rdx
    rax = v6025;

    // 0x141ce80f0: mov rcx, r15
    rcx = v5439;

    // 0x141ce8117: add rcx, rdx
    rcx = v6103;

    // 0x141ce811e: mov rdx, r10
    rdx = v5430;

    // 0x141ce813f: mov rcx, r15
    rcx = v5439;

    // 0x141ce8166: add rcx, rdx
    rcx = v6190;

    // 0x141ce8176: mov rdi, r10
    rdi = v5430;

    // 0x141ce818e: mov r10, r8
    r10 = v5495;

    // 0x141ce81a3: mov r8, r9
    r8 = v6001;

    // 0x141ce81b4: mov rsi, rdx
    rsi = v6262;

    // 0x141ce81ce: mov r9, rdi
    r9 = v6219;

    // 0x141ce820a: mov rdi, r15
    rdi = v5439;

    // 0x141ce8224: mov rdi, r11
    rdi = v6323;

    // 0x141ce8227: sub rax, r11
    rax = v6406;

    // 0x141ce822a: add rdi, rcx
    rdi = v6288;

    // 0x141ce8235: sub rdx, rax
    rdx = v6436;

    // 0x141ce8245: add rcx, rsi
    rcx = v6454;

    // 0x141ce824b: add rdi, rax
    rdi = v6470;

    // 0x141ce8252: add rdi, rcx
    rdi = v6478;

    // 0x141ce825e: mov r15, qword ptr [rbp - 0x20]
    r15 = v3109;

    // 0x141ce8262: mov rdi, r15
    rdi = v6511;

    // 0x141ce8276: mov rax, r9
    rax = v6536;

    // 0x141ce8297: add rsi, rcx
    rsi = v6571;

    // 0x141ce829a: mov rcx, rsi
    rcx = v6586;

    // 0x141ce829d: add rsi, rax
    rsi = v6542;

    // 0x141ce82e0: mov rbx, rdx
    rbx = v6624;

    // 0x141ce8352: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6549;

    // 0x141ce835a: mov r15, qword ptr [rbp - 0x20]
    r15 = v3109;

    // 0x141ce835e: mov rax, r15
    rax = v6888;

    // 0x141ce8370: mov rax, rdx
    rax = v6624;

    // 0x141ce8379: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6606;

    // 0x141ce83eb: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2794;

    // 0x141ce840a: sub r14, rcx
    r14 = v7168;

    // 0x141ce840d: add rcx, r11
    rcx = v7117;

    // 0x141ce8415: add r14, rcx
    r14 = v7184;

    // 0x141ce8422: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6490;

    // 0x141ce8434: mov rdx, r15
    rdx = v6888;

    // 0x141ce8437: xor rdx, rax
    rdx = v7219;

    // 0x141ce843e: mov rcx, rdx
    rcx = v7230;

    // 0x141ce8445: mov rsi, rdx
    rsi = v7230;

    // 0x141ce8452: mov r9, rsi
    r9 = v7259;

    // 0x141ce845f: mov rdi, r15
    rdi = v6888;

    // 0x141ce8462: xor rdi, rsi
    rdi = v7268;

    // 0x141ce8469: mov rcx, rdi
    rcx = v7279;

    // 0x141ce8470: mov rdx, rdi
    rdx = v7279;

    // 0x141ce848f: mov rsi, r15
    rsi = v6888;

    // 0x141ce8492: xor rsi, rax
    rsi = v7323;

    // 0x141ce8499: mov rcx, rsi
    rcx = v7334;

    // 0x141ce84a0: mov r8, rsi
    r8 = v7334;

    // 0x141ce84cb: mov rsi, r15
    rsi = v6888;

    // 0x141ce84ce: xor rsi, rax
    rsi = v7390;

    // 0x141ce84d5: mov rcx, rsi
    rcx = v7401;

    // 0x141ce84dc: mov r8, rsi
    r8 = v7401;

    // 0x141ce8527: mov r8, r15
    r8 = v6888;

    // 0x141ce852a: xor r8, rdi
    r8 = v7501;

    // 0x141ce8531: mov rcx, r8
    rcx = v7512;

    // 0x141ce8538: mov r9, r8
    r9 = v7512;

    // 0x141ce8576: mov r8, rcx
    r8 = v7580;

    // 0x141ce8579: mov r9, rcx
    r9 = v7580;

    // 0x141ce857c: xor r8, rdx
    r8 = v7584;

    // 0x141ce8583: mov rcx, r8
    rcx = v7597;

    // 0x141ce858a: mov rdi, r8
    rdi = v7597;

    // 0x141ce85ab: mov r8, r9
    r8 = v7588;

    // 0x141ce85ae: mov r10, r9
    r10 = v7588;

    // 0x141ce85b1: xor r8, rsi
    r8 = v7655;

    // 0x141ce85b8: mov rcx, r8
    rcx = v7668;

    // 0x141ce85bf: mov rdx, r8
    rdx = v7668;

    // 0x141ce85ee: xor r9, r8
    r9 = v7724;

    // 0x141ce85f5: mov rcx, r9
    rcx = v7744;

    // 0x141ce85fc: mov rdi, r9
    rdi = v7744;

    // 0x141ce861a: mov r9, r10
    r9 = v7659;

    // 0x141ce861d: xor r9, r8
    r9 = v7791;

    // 0x141ce8624: mov rcx, r9
    rcx = v7802;

    // 0x141ce862b: mov r10, r9
    r10 = v7802;

    // 0x141ce866e: sub r13, r11
    r13 = v7889;

    // 0x141ce8683: mov rdx, rbx
    rdx = v7137;

    // 0x141ce8696: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3122;

    // 0x141ce869d: mov rcx, r14
    rcx = v7936;

    // 0x141ce86a0: shr rcx, 0x36
    rcx = t2;

    // 0x141ce86a4: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3083;

    // 0x141ce86ab: imul rsi, r12
    rsi = t3;

    // 0x141ce86af: mov r9, rsi
    r9 = v7949;

    // 0x141ce86b2: shr r9, 0x36
    r9 = t4;

    // 0x141ce86b6: add r9d, ecx
    r9 = t5;

    // 0x141ce86c0: mov rcx, r14
    rcx = v7936;

    // 0x141ce86c3: shr rcx, 0x1b
    rcx = t6;

    // 0x141ce86cc: mov r10d, ecx
    r10 = t7;

    // 0x141ce86cf: and r10d, edi
    r10 = t8;

    // 0x141ce86d2: mov r11, rsi
    r11 = v7949;

    // 0x141ce86d5: shr r11, 0x1b
    r11 = t9;

    // 0x141ce86d9: mov ebx, r14d
    rbx = t10;

    // 0x141ce86dc: and ebx, edi
    rbx = t11;

    // 0x141ce86de: lea r8d, [rsi + r14]
    r8 = t12;

    // 0x141ce86e2: mov rax, r14
    rax = v7936;

    // 0x141ce86e5: and r8d, edi
    r8 = t13;

    // 0x141ce86ee: seta r14b
    r14 = t14;

    // 0x141ce86f2: add r11d, r14d
    r11 = t15;

    // 0x141ce86f5: add ecx, r11d
    rcx = t16;

    // 0x141ce86f8: mov ebx, ecx
    rbx = t16;

    // 0x141ce86fa: and ebx, edi
    rbx = t17;

    // 0x141ce8702: seta r15b
    r15 = t18;

    // 0x141ce8710: sete r10b
    r10 = t19;

    // 0x141ce8714: and r10d, r14d
    r10 = t20;

    // 0x141ce8717: or r10d, r15d
    r10 = t21;

    // 0x141ce871a: add r10d, r9d
    r10 = t22;

    // 0x141ce871d: add esi, eax
    rsi = t23;

    // 0x141ce871f: add esi, 0x7fffff8
    rsi = t24;

    // 0x141ce8725: and esi, edi
    rsi = t25;

    // 0x141ce872d: seta r11b
    r11 = t26;

    // 0x141ce8731: lea esi, [r11 + rcx]
    rsi = t27;

    // 0x141ce8735: dec esi
    rsi = t28;

    // 0x141ce8737: and esi, edi
    rsi = t29;

    // 0x141ce873b: seta bl
    rbx = t30;

    // 0x141ce8755: add r9, r12
    r9 = t31;

    // 0x141ce8758: add r9, rsi
    r9 = t32;

    // 0x141ce875b: shr rax, 0x3f
    rax = t33;

    // 0x141ce875f: shr r9, 0x3f
    r9 = t34;

    // 0x141ce8763: mov edi, eax
    rdi = t35;

    // 0x141ce8765: xor edi, r9d
    rdi = t36;

    // 0x141ce8768: shl rcx, 0x1b
    rcx = t37;

    // 0x141ce876c: or r8, rcx
    r8 = t38;

    // 0x141ce8779: and r9, r8
    r9 = t39;

    // 0x141ce877c: or r11b, bl
    r11 = t40;

    // 0x141ce877f: movzx ecx, r11b
    rcx = t41;

    // 0x141ce8783: lea r11d, [rcx + r10]
    r11 = t42;

    // 0x141ce8787: dec r11d
    r11 = t43;

    // 0x141ce878a: shl r10, 0x36
    r10 = t44;

    // 0x141ce878e: or r9, r10
    r9 = t45;

    // 0x141ce8791: shr r11d, 9
    r11 = t46;

    // 0x141ce8795: and r11d, 1
    r11 = t47;

    // 0x141ce8799: mov ebx, eax
    rbx = t48;

    // 0x141ce879b: xor bl, r11b
    rbx = t49;

    // 0x141ce879e: and bl, dil
    rbx = t50;

    // 0x141ce87ab: mov r14, r9
    r14 = v8323;

    // 0x141ce87ae: xor r14, r10
    r14 = t51;

    // 0x141ce87b1: imul r14, r10
    r14 = t52;

    // 0x141ce87b5: mov rcx, r14
    rcx = v8374;

    // 0x141ce87b8: shr rcx, 0x3c
    rcx = t53;

    // 0x141ce87bc: mov r8, r14
    r8 = v8374;

    // 0x141ce87bf: shr r8, 0x20
    r8 = t54;

    // 0x141ce87c3: shr r8, cl
    r8 = t55;

    // 0x141ce87c6: xor bl, r11b
    rbx = t56;

    // 0x141ce87c9: xor r8, r14
    r8 = t57;

    // 0x141ce87cc: imul r8, r10
    r8 = t58;

    // 0x141ce87da: mov r11, r9
    r11 = v8323;

    // 0x141ce87dd: xor r11, r10
    r11 = t59;

    // 0x141ce87e0: imul r11, r10
    r11 = t60;

    // 0x141ce87e4: mov rcx, r11
    rcx = v8432;

    // 0x141ce87e7: shr rcx, 0x3c
    rcx = t61;

    // 0x141ce87eb: mov r14, r11
    r14 = v8432;

    // 0x141ce87ee: shr r14, 0x20
    r14 = t62;

    // 0x141ce87f2: shr r14, cl
    r14 = t63;

    // 0x141ce87f5: xor r14, r11
    r14 = t64;

    // 0x141ce87f8: imul r14, r10
    r14 = t65;

    // 0x141ce87fc: xor r14, r8
    r14 = t66;

    // 0x141ce8809: xor r10, r14
    r10 = t67;

    // 0x141ce8816: mov r14, r9
    r14 = v8323;

    // 0x141ce8819: xor r14, r11
    r14 = t68;

    // 0x141ce881c: imul r14, r11
    r14 = t69;

    // 0x141ce8820: mov rcx, r14
    rcx = v8499;

    // 0x141ce8823: shr rcx, 0x3c
    rcx = t70;

    // 0x141ce8827: mov r15, r14
    r15 = v8499;

    // 0x141ce882a: shr r15, 0x20
    r15 = t71;

    // 0x141ce882e: shr r15, cl
    r15 = t72;

    // 0x141ce8831: xor r15, r14
    r15 = t73;

    // 0x141ce8834: imul r15, r11
    r15 = t74;

    // 0x141ce8838: xor r15, r8
    r15 = t75;

    // 0x141ce8845: xor r11, r15
    r11 = t76;

    // 0x141ce8852: xor r9, r14
    r9 = t77;

    // 0x141ce8855: imul r9, r14
    r9 = t78;

    // 0x141ce8859: mov rcx, r9
    rcx = v8564;

    // 0x141ce885c: shr rcx, 0x3c
    rcx = t79;

    // 0x141ce8860: mov r15, r9
    r15 = v8564;

    // 0x141ce8863: shr r15, 0x20
    r15 = t80;

    // 0x141ce8867: shr r15, cl
    r15 = t81;

    // 0x141ce886a: or r11, r10
    r11 = t82;

    // 0x141ce886d: xor r15, r9
    r15 = t83;

    // 0x141ce8870: imul r15, r14
    r15 = t84;

    // 0x141ce8874: xor r15, r8
    r15 = t85;

    // 0x141ce8881: xor rcx, r15
    rcx = t86;

    // 0x141ce8884: or rcx, r11
    rcx = t87;

    // 0x141ce8887: not bl
    rbx = t88;

    // 0x141ce8889: setne cl
    rcx = t89;

    // 0x141ce888c: and cl, bl
    rcx = t90;

    // 0x141ce888e: xor al, cl
    rax = t91;

    // 0x141ce8890: and al, dil
    rax = t92;

    // 0x141ce8893: xor al, cl
    rax = t93;

    // 0x141ce8895: movzx ecx, al
    rcx = t94;

    // 0x141ce889b: mov rax, qword ptr [rbp - 0x38]
    rax = v2884;

    // 0x141ce88a5: or rax, qword ptr [rbp - 0x28]
    rax = v7971;

    // 0x141ce88b4: add r13, qword ptr [rbp - 0x10]
    r13 = v7874;

    // 0x141ce88c2: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3096;

    // 0x141ce88c9: mov rdi, r10
    rdi = v8729;

    // 0x141ce88cc: xor rdi, rax
    rdi = t95;

    // 0x141ce88cf: imul rdi, rax
    rdi = t96;

    // 0x141ce88d3: mov rcx, rdi
    rcx = v8740;

    // 0x141ce88d6: shr rcx, 0x3c
    rcx = t97;

    // 0x141ce88da: mov rsi, rdi
    rsi = v8740;

    // 0x141ce88dd: shr rsi, 0x20
    rsi = t98;

    // 0x141ce88e1: shr rsi, cl
    rsi = t99;

    // 0x141ce88e4: xor rsi, rdi
    rsi = t100;

    // 0x141ce88f1: mov r9, r10
    r9 = v8729;

    // 0x141ce88f4: xor r9, r8
    r9 = t101;

    // 0x141ce88f7: imul r9, r8
    r9 = t102;

    // 0x141ce88fb: mov rcx, r9
    rcx = v8787;

    // 0x141ce88fe: shr rcx, 0x3c
    rcx = t103;

    // 0x141ce8902: mov rdi, r9
    rdi = v8787;

    // 0x141ce8905: shr rdi, 0x20
    rdi = t104;

    // 0x141ce8909: shr rdi, cl
    rdi = t105;

    // 0x141ce890c: imul rsi, rax
    rsi = t106;

    // 0x141ce8910: xor rdi, r9
    rdi = t107;

    // 0x141ce8913: imul rdi, r8
    rdi = t108;

    // 0x141ce8917: xor rdi, rsi
    rdi = t109;

    // 0x141ce8924: mov r8, r10
    r8 = v8729;

    // 0x141ce8927: xor r8, rax
    r8 = t110;

    // 0x141ce892a: imul r8, rax
    r8 = t111;

    // 0x141ce892e: mov rcx, r8
    rcx = v8849;

    // 0x141ce8931: shr rcx, 0x3c
    rcx = t112;

    // 0x141ce8935: mov r9, r8
    r9 = v8849;

    // 0x141ce8938: shr r9, 0x20
    r9 = t113;

    // 0x141ce893c: shr r9, cl
    r9 = t114;

    // 0x141ce8949: xor rcx, rdi
    rcx = t115;

    // 0x141ce894c: xor r9, r8
    r9 = t116;

    // 0x141ce894f: imul r9, rax
    r9 = t117;

    // 0x141ce8953: xor r9, rsi
    r9 = t118;

    // 0x141ce8960: xor rdi, r9
    rdi = t119;

    // 0x141ce8963: mov r8, qword ptr [rbp - 0x48]
    r8 = v2841;

    // 0x141ce896c: mov r15, rdx
    r15 = v7917;

    // 0x141ce8979: sub rax, r13
    rax = v8927;

    // 0x141ce8987: or rdi, rcx
    rdi = t120;

    // 0x141ce898a: sete bl
    rbx = t121;

    // 0x141ce899a: mov r8, r10
    r8 = v8729;

    // 0x141ce899d: xor r8, rdi
    r8 = t122;

    // 0x141ce89a0: imul r8, rdi
    r8 = t123;

    // 0x141ce89a4: mov rcx, r8
    rcx = v8981;

    // 0x141ce89a7: shr rcx, 0x3c
    rcx = t124;

    // 0x141ce89ab: mov r9, r8
    r9 = v8981;

    // 0x141ce89ae: shr r9, 0x20
    r9 = t125;

    // 0x141ce89b2: shr r9, cl
    r9 = t126;

    // 0x141ce89b5: xor r9, r8
    r9 = t127;

    // 0x141ce89b8: imul r9, rdi
    r9 = t128;

    // 0x141ce89bc: xor r9, rsi
    r9 = t129;

    // 0x141ce89cf: sete r12b
    r12 = t130;

    // 0x141ce89dd: mov r8, r10
    r8 = v8729;

    // 0x141ce89e0: xor r8, rdi
    r8 = t131;

    // 0x141ce89e3: imul r8, rdi
    r8 = t132;

    // 0x141ce89e7: mov rcx, r8
    rcx = v9058;

    // 0x141ce89ea: shr rcx, 0x3c
    rcx = t133;

    // 0x141ce89ee: mov r9, r8
    r9 = v9058;

    // 0x141ce89f1: shr r9, 0x20
    r9 = t134;

    // 0x141ce89f5: shr r9, cl
    r9 = t135;

    // 0x141ce89fe: xor r9, r8
    r9 = t136;

    // 0x141ce8a01: imul r9, rdi
    r9 = t137;

    // 0x141ce8a05: xor r9, rsi
    r9 = t138;

    // 0x141ce8a08: sub r9, r13
    r9 = v9107;

    // 0x141ce8a0b: sub r9, rax
    r9 = v9114;

    // 0x141ce8a18: add rsi, r9
    rsi = t139;

    // 0x141ce8a25: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3070;

    // 0x141ce8a2c: mov r9, r14
    r9 = v9142;

    // 0x141ce8a36: mov rcx, r9
    rcx = v9153;

    // 0x141ce8a3d: mov rdi, r9
    rdi = v9153;

    // 0x141ce8a51: mov r11, r14
    r11 = v9142;

    // 0x141ce8a5b: mov rcx, r11
    rcx = v9193;

    // 0x141ce8a62: mov rbx, r11
    rbx = v9193;

    // 0x141ce8a94: mov r10, r14
    r10 = v9142;

    // 0x141ce8a9e: mov rcx, r10
    rcx = v9271;

    // 0x141ce8aa5: mov r11, r10
    r11 = v9271;

    // 0x141ce8ad3: mov r11, r14
    r11 = v9142;

    // 0x141ce8add: mov rcx, r11
    rcx = v9345;

    // 0x141ce8ae4: mov r10, r11
    r10 = v9345;

    // 0x141ce8b09: mov r10, qword ptr [rbp - 0x40]
    r10 = v2914;

    // 0x141ce8b17: add rdi, r13
    rdi = v8719;

    // 0x141ce8b24: sub r8, rdi
    r8 = v9426;

    // 0x141ce8b4f: mov rdx, rcx
    rdx = v9478;

    // 0x141ce8b60: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3225;

    // 0x141ce8b6e: mov rcx, r10
    rcx = v9509;

    // 0x141ce8b75: mov rbx, r10
    rbx = v9509;

    // 0x141ce8b94: mov rcx, rbx
    rcx = v9549;

    // 0x141ce8b97: sub rcx, r13
    rcx = v9567;

    // 0x141ce8b9a: sub rcx, rax
    rcx = v9569;

    // 0x141ce8b9d: sub rcx, rsi
    rcx = v9577;

    // 0x141ce8ba0: sub rcx, r8
    rcx = v9585;

    // 0x141ce8bb0: add rdi, qword ptr [rbp - 0xf8]
    rdi = v3044;

    // 0x141ce8bb7: add rdi, r8
    rdi = v9611;

    // 0x141ce8bcb: add rcx, rax
    rcx = v9629;

    // 0x141ce8bd2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8937;

    // 0x141ce8c02: mov rdi, rax
    rdi = v9701;

    // 0x141ce8c05: mov r11, qword ptr [rbp - 0x20]
    r11 = v3109;

    // 0x141ce8c11: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7626;

    // 0x141ce8c3c: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3057;

    // 0x141ce8c4a: lea r8, [rdi + rbx]
    r8 = t140;

    // 0x141ce8c5c: imul r14, rbx
    r14 = t141;

    // 0x141ce8c60: add r14, rdi
    r14 = t142;

    // 0x141ce8c63: sub r14, rdx
    r14 = v9786;

    // 0x141ce8c66: mov r13, qword ptr [rbp - 0x90]
    r13 = v8697;

    // 0x141ce8c75: or r10, r12
    r10 = v9808;

    // 0x141ce8c7f: mov rcx, rsi
    rcx = v9660;

    // 0x141ce8c82: mov rdi, rsi
    rdi = v9660;

    // 0x141ce8c85: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2792;

    // 0x141ce8cb1: add r9, rsi
    r9 = v9851;

    // 0x141ce8cbf: mov rdi, r12
    rdi = v9089;

    // 0x141ce8ccc: add r9, rax
    r9 = v9897;

    // 0x141ce8cda: sub rax, r9
    rax = v9757;

    // 0x141ce8ce7: add r9, rax
    r9 = v9930;

    // 0x141ce8cf5: sub rax, r9
    rax = v9922;

    // 0x141ce8d02: add r9, rax
    r9 = v9963;

    // 0x141ce8d0d: or rdi, rcx
    rdi = v9828;

    // 0x141ce8d10: sub r8, rdx
    r8 = v9774;

    // 0x141ce8d13: sub r8, r14
    r8 = v9995;

    // 0x141ce8d1a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2959;

    // 0x141ce8d21: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9680;

    // 0x141ce8d2b: sub rsi, rdx
    rsi = v10019;

    // 0x141ce8d2e: sub rsi, r14
    rsi = v10027;

    // 0x141ce8d31: sub rsi, r8
    rsi = v10035;

    // 0x141ce8d34: mov r9, rsi
    r9 = v10043;

    // 0x141ce8d4e: imul r9, rbx
    r9 = t143;

    // 0x141ce8d52: add r9, qword ptr [rbp - 0x100]
    r9 = t144;

    // 0x141ce8d59: sub r9, rdx
    r9 = v10069;

    // 0x141ce8d5c: add rdx, rcx
    rdx = v10017;

    // 0x141ce8d5f: sub r9, r14
    r9 = v10077;

    // 0x141ce8d62: add rdx, r14
    rdx = v10085;

    // 0x141ce8d65: sub r9, r8
    r9 = v10093;

    // 0x141ce8d68: add rdx, r8
    rdx = v10101;

    // 0x141ce8d6b: mov r12, qword ptr [rbp - 0xb8]
    r12 = v9436;

    // 0x141ce8d76: sub r9, rsi
    r9 = v10109;

    // 0x141ce8d79: add rdx, rsi
    rdx = v10117;

    // 0x141ce8d8e: add rcx, r9
    rcx = v10149;

    // 0x141ce8d91: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2673;

    // 0x141ce8d98: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9641;

    // 0x141ce8dad: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t145;

    // 0x141ce8dbf: add rcx, rdx
    rcx = t146;

    // 0x141ce8dc2: mov edx, dword ptr [rbp - 0x58]
    rdx = t94;

    // 0x141ce8dc5: xor dl, 1
    rdx = t147;

    // 0x141ce8dc8: movzx edx, dl
    rdx = t148;

    // 0x141ce8dd2: mov r9, r10
    r9 = v9810;

    // 0x141ce8dd5: or r9, rdx
    r9 = t149;

    // 0x141ce8dd8: imul r9, rcx
    r9 = t150;

    // 0x141ce8ddc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7117;

    // 0x141ce8de0: mov rsi, qword ptr [rbp - 0x110]
    rsi = v9734;

    // 0x141ce8de7: add rdx, rsi
    rdx = v10248;

    // 0x141ce8dee: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7588;

    // 0x141ce8df9: add rsi, rcx
    rsi = v10281;

    // 0x141ce8dfc: mov r8, rcx
    r8 = v10281;

    // 0x141ce8e03: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9713;

    // 0x141ce8e07: sub rcx, rsi
    rcx = v10306;

    // 0x141ce8e24: sub rcx, rdi
    rcx = v10337;

    // 0x141ce8e2e: sub rcx, r8
    rcx = v10345;

    // 0x141ce8e48: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7457;

    // 0x141ce8e57: add r11, rcx
    r11 = v10384;

    // 0x141ce8e6c: lea rcx, [r11 + r13]
    rcx = v10398;

    // 0x141ce8e82: add rcx, r14
    rcx = v10420;

    // 0x141ce8e92: mov rsi, r12
    rsi = v10125;

    // 0x141ce8e9d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9549;

    // 0x141ce8ea7: sub rcx, r13
    rcx = v10473;

    // 0x141ce8eaa: sub rcx, r14
    rcx = v10481;

    // 0x141ce8ead: sub rcx, rdx
    rcx = v10489;

    // 0x141ce8ebd: sub rax, qword ptr [rbp - 0x70]
    rax = v9955;

    // 0x141ce8ecb: add rcx, rax
    rcx = v10523;

    // 0x141ce8ed6: sub rax, rcx
    rax = v10515;

    // 0x141ce8ee3: add rcx, rax
    rcx = v10556;

    // 0x141ce8ee6: mov r10, rcx
    r10 = v10558;

    // 0x141ce8ee9: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x141ce8efe: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t151;

    // 0x141ce8f06: mov r12, qword ptr [rbp - 0x40]
    r12 = v9478;

    // 0x141ce8f12: mov rax, qword ptr [rbp - 0x20]
    rax = v10308;

    // 0x141ce8f16: sub rax, rdi
    rax = v10597;

    // 0x141ce8f19: sub rax, rbx
    rax = v10599;

    // 0x141ce8f2a: mov rcx, r12
    rcx = v10587;

    // 0x141ce8f2d: or rdi, r12
    rdi = v10632;

    // 0x141ce8f30: mov r12, qword ptr [rbp - 0x108]
    r12 = v9810;

    // 0x141ce8f37: or r12, rsi
    r12 = v10648;

    // 0x141ce8f3a: mov rax, rsi
    rax = v10454;

    // 0x141ce8f3d: or r12, rcx
    r12 = v10650;

    // 0x141ce8f50: mov rsi, rcx
    rsi = v10639;

    // 0x141ce8f53: or rsi, rax
    rsi = v10657;

    // 0x141ce8f60: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3083;

    // 0x141ce8f67: imul rcx, r8
    rcx = t152;

    // 0x141ce8f75: imul rax, r8
    rax = t153;

    // 0x141ce8f79: sub rax, r9
    rax = t154;

    // 0x141ce8f86: add rax, r8
    rax = t155;

    // 0x141ce8f89: add r9, rcx
    r9 = t156;

    // 0x141ce8f96: add rcx, r9
    rcx = t157;

    // 0x141ce8f9d: add rcx, rax
    rcx = v10747;

    // 0x141ce8fa0: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2673;

    // 0x141ce8fbd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x141ce8fc1: add rax, rcx
    rax = v10786;

    // 0x141ce8fc4: mov r9, qword ptr [rbp - 0x88]
    r9 = v9880;

    // 0x141ce8fcb: add rax, r9
    rax = v10788;

    // 0x141ce8fce: mov r8, qword ptr [rbp - 0x60]
    r8 = v9857;

    // 0x141ce8fd2: sub r8, r9
    r8 = v10806;

    // 0x141ce8fd9: add r8, rax
    r8 = v10798;

    // 0x141ce8fe3: add rdx, qword ptr [rbp - 0xe0]
    rdx = v3096;

    // 0x141ce8ff1: mov rax, qword ptr [rbp - 0x30]
    rax = v10281;

    // 0x141ce8ff5: add rax, qword ptr [rbp - 0x18]
    rax = v10252;

    // 0x141ce8ff9: add rax, qword ptr [rbp - 0xc8]
    rax = v10860;

    // 0x141ce9000: add rax, rbx
    rax = v10868;

    // 0x141ce9003: add rax, qword ptr [rbp - 0x20]
    rax = v10876;

    // 0x141ce903a: imul rcx, rdi
    rcx = v10911;

    // 0x141ce9048: or r12, qword ptr [rbp - 0xd0]
    r12 = t158;

    // 0x141ce9059: imul rax, r12
    rax = t159;

    // 0x141ce9067: add rcx, rax
    rcx = t160;

    // 0x141ce906a: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t161;

    // 0x141ce9079: imul rdi, qword ptr [rbp - 0x120]
    rdi = v3025;

    // 0x141ce908b: add rax, rdi
    rax = t162;

    // 0x141ce909c: add r11, r13
    r11 = v11015;

    // 0x141ce909f: add r11, r14
    r11 = v11023;

    // 0x141ce90a2: add r11, qword ptr [rbp - 0x28]
    r11 = v11031;

    // 0x141ce90b3: add rax, qword ptr [rbp - 0x10]
    rax = v11049;

    // 0x141ce90be: add r15, qword ptr [rbp - 0x80]
    r15 = v2854;

    // 0x141ce90c2: add r15, qword ptr [rbp - 0xb0]
    r15 = v11076;

    // 0x141ce90c9: add r15, qword ptr [rbp - 0xa8]
    r15 = v11084;

    // 0x141ce90d0: add r15, qword ptr [rbp - 0x70]
    r15 = v11092;

    // 0x141ce90d4: add r15, qword ptr [rbp - 0x38]
    r15 = v11100;

    // 0x141ce90d8: add r15, qword ptr [rbp - 0x68]
    r15 = v11108;

    // 0x141ce90ed: mov r12, r10
    r12 = v10767;

    // 0x141ce90f7: pop rbp
    rbp = v2057;

    // 0x1403f97f0: mov rsp, r12
    rsp = v11142;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10161;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10759;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10839;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10884;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10933;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10975;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10996;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f9800: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403fa7b4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14022a424: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022a435: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ce76fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ce7722: cmp r15, rax
    *(bytes<0>*)<sym> = 0x16b0643152cc105f;

    // 0x141ce7725: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141ce7733: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfa9f63f1978d1ef1;

    // 0x141ce7746: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd43a41433ea1180e;

    // 0x141ce774c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2841;

    // 0x141ce7758: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2854;

    // 0x141ce7768: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfa9f63f1978d1ef2;

    // 0x141ce776f: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2884;

    // 0x141ce7780: cmp r15, rax
    *(bytes<0>*)<sym> = 0x16b0643152cc1060;

    // 0x141ce77bf: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v2959;

    // 0x141ce77dd: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141ce77ed: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x9c;
    *(uint8_t*)0x7fff001fed1e = 0x7;
    *(uint8_t*)0x7fff001fed1d = 0xb4;
    *(uint8_t*)0x7fff001fed1c = 0xed;
    *(uint8_t*)0x7fff001fed1b = 0xd9;
    *(uint8_t*)0x7fff001fed1a = 0xd8;
    *(uint8_t*)0x7fff001fed19 = 0x30;
    *(uint64_t*)0x7fff001fed18 = v3004;

    // 0x141ce7806: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t247;
    *(uint8_t*)0x7fff001fed16 = t248;
    *(uint8_t*)0x7fff001fed15 = t249;
    *(uint8_t*)0x7fff001fed14 = t250;
    *(uint8_t*)0x7fff001fed13 = t251;
    *(uint8_t*)0x7fff001fed12 = t252;
    *(uint8_t*)0x7fff001fed11 = t253;
    *(uint64_t*)0x7fff001fed10 = v3025;

    // 0x141ce7811: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x73;
    *(uint8_t*)0x7fff001fed3e = 0xb8;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0xf;
    *(uint8_t*)0x7fff001fed3b = 0x44;
    *(uint8_t*)0x7fff001fed3a = 0x8;
    *(uint8_t*)0x7fff001fed39 = 0x17;
    *(uint64_t*)0x7fff001fed38 = v3044;

    // 0x141ce781d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t254;
    *(uint8_t*)0x7fff001fed6e = t255;
    *(uint8_t*)0x7fff001fed6d = t256;
    *(uint8_t*)0x7fff001fed6c = t257;
    *(uint8_t*)0x7fff001fed6b = t258;
    *(uint8_t*)0x7fff001fed6a = t259;
    *(uint8_t*)0x7fff001fed69 = t260;
    *(uint64_t*)0x7fff001fed68 = v3057;

    // 0x141ce7829: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3070;

    // 0x141ce7838: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t261;
    *(uint8_t*)0x7fff001fed5e = t262;
    *(uint8_t*)0x7fff001fed5d = t263;
    *(uint8_t*)0x7fff001fed5c = t264;
    *(uint8_t*)0x7fff001fed5b = t265;
    *(uint8_t*)0x7fff001fed5a = t266;
    *(uint8_t*)0x7fff001fed59 = t267;
    *(uint64_t*)0x7fff001fed58 = v3083;

    // 0x141ce7847: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t268;
    *(uint8_t*)0x7fff001fed56 = t269;
    *(uint8_t*)0x7fff001fed55 = t270;
    *(uint8_t*)0x7fff001fed54 = t271;
    *(uint8_t*)0x7fff001fed53 = t272;
    *(uint8_t*)0x7fff001fed52 = t273;
    *(uint8_t*)0x7fff001fed51 = t274;
    *(uint64_t*)0x7fff001fed50 = v3096;

    // 0x141ce7856: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3109;

    // 0x141ce7862: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t275;
    *(uint8_t*)0x7fff001fed4e = t276;
    *(uint8_t*)0x7fff001fed4d = t277;
    *(uint8_t*)0x7fff001fed4c = t278;
    *(uint8_t*)0x7fff001fed4b = t279;
    *(uint8_t*)0x7fff001fed4a = t280;
    *(uint8_t*)0x7fff001fed49 = t281;
    *(uint64_t*)0x7fff001fed48 = v3122;

    // 0x141ce7869: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001fecf0 = v2979;

    // 0x141ce7870: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3146;

    // 0x141ce7924: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7165bfa42e97c3f1;

    // 0x141ce7959: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3325;

    // 0x141ce796c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6f6ede0731405d03;

    // 0x141ce799d: mov dword ptr [rbp - 0xb0], r14d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141ce79ba: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4106977ce8de6439;

    // 0x141ce79c0: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141ce79e2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3563;

    // 0x141ce79f3: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x141ce7a05: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3617;

    // 0x141ce7a31: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2914;

    // 0x141ce7a41: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3701;

    // 0x141ce7a4f: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3716;

    // 0x141ce7a5a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3736;

    // 0x141ce7a82: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3225;

    // 0x141ce7a97: cmp edx, r15d
    *(bytes<0>*)<sym> = 0xc68aa;

    // 0x141ce7aa6: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1364ea;

    // 0x141ce7ab0: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141ce7ac4: test edx, edx
    *(bytes<0>*)<sym> = 0xc68aa;

    // 0x141ce7ae0: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xc9b16;

    // 0x141ce7aef: test r9d, r9d
    *(bytes<0>*)<sym> = 0xc9b16;

    // 0x141ce7b21: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x577cc;

    // 0x141ce7b2e: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1a8834;

    // 0x141ce7b44: test r9d, r9d
    *(bytes<0>*)<sym> = 0x577cc;

    // 0x141ce7cd1: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4655;

    // 0x141ce7ce0: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4677;

    // 0x141ce7d03: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4735;

    // 0x141ce7d14: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4755;

    // 0x141ce7d4a: cmp rdi, r8
    *(bytes<0>*)<sym> = v4798;

    // 0x141ce7d83: cmp rcx, r8
    *(bytes<0>*)<sym> = v4862;

    // 0x141ce7dd3: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v5009;

    // 0x141ce7dde: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5024;

    // 0x141ce7df4: cmp r12, rax
    *(bytes<0>*)<sym> = v5057;

    // 0x141ce7e06: cmp rax, r9
    *(bytes<0>*)<sym> = v5061;

    // 0x141ce7e32: cmp r8, qword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = v5151;

    // 0x141ce7e4a: cmp r11, r8
    *(bytes<0>*)<sym> = v5093;

    // 0x141ce7e50: cmp rdx, r9
    *(bytes<0>*)<sym> = v4986;

    // 0x141ce7e77: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce7e8a: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce7ecc: mov dword ptr [rcx + r11], eax
    *(uint32_t*)0x7fff001fecf0 = 0xa2eca8ae;

    // 0x141ce80dd: movdqu xmmword ptr [rax + r11], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0xbe2136536135589e;

    // 0x141ce812d: mov word ptr [rcx + r11], ax
    *(uint16_t*)0x7fff001fecf0 = 0x56d2;

    // 0x141ce8191: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xaa;
    *(uint8_t*)0x7fff001fecf6 = 0x1e;
    *(uint8_t*)0x7fff001fecf5 = 0xbd;
    *(uint8_t*)0x7fff001fecf4 = 0x9c;
    *(uint8_t*)0x7fff001fecf3 = 0x1d;
    *(uint8_t*)0x7fff001fecf2 = 0x61;
    *(uint8_t*)0x7fff001fecf1 = 0xce;
    *(uint64_t*)0x7fff001fecf0 = v6231;

    // 0x141ce81ed: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x30;

    // 0x141ce8255: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6490;

    // 0x141ce8284: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6549;

    // 0x141ce8293: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6571;

    // 0x141ce82ad: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6606;

    // 0x141ce82f3: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce82fc: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce8326: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce832f: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce837d: cmp qword ptr [rbp - 0x18], rdi
    *(bytes<0>*)<sym> = v6571;

    // 0x141ce8384: cmp rdx, rdi
    *(bytes<0>*)<sym> = v6624;

    // 0x141ce83a4: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce83b2: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce83dd: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7117;

    // 0x141ce8426: mov qword ptr [rax + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v7196;

    // 0x141ce8500: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xa1;
    *(uint8_t*)0x7fff001fed9e = 0xf6;
    *(uint8_t*)0x7fff001fed9d = 0xeb;
    *(uint8_t*)0x7fff001fed9c = 0x83;
    *(uint8_t*)0x7fff001fed9b = 0x30;
    *(uint8_t*)0x7fff001fed9a = 0xb1;
    *(uint8_t*)0x7fff001fed99 = 0x1f;
    *(uint64_t*)0x7fff001fed98 = v7457;

    // 0x141ce8558: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x20c2a58f35d60007;

    // 0x141ce8596: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7626;

    // 0x141ce85ea: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v7588;

    // 0x141ce8660: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7874;

    // 0x141ce86b6: add r9d, ecx
    *(bytes<0>*)<sym> = t282;

    // 0x141ce86bc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7971;

    // 0x141ce86cc: mov r10d, ecx
    *(bytes<0>*)<sym> = t283;

    // 0x141ce86cf: and r10d, edi
    *(bytes<0>*)<sym> = t284;

    // 0x141ce86d9: mov ebx, r14d
    *(bytes<0>*)<sym> = t285;

    // 0x141ce86dc: and ebx, edi
    *(bytes<0>*)<sym> = t286;

    // 0x141ce86de: lea r8d, [rsi + r14]
    *(bytes<0>*)<sym> = t287;

    // 0x141ce86e5: and r8d, edi
    *(bytes<0>*)<sym> = t288;

    // 0x141ce86eb: cmp ebx, r8d
    *(bytes<0>*)<sym> = t289;

    // 0x141ce86f2: add r11d, r14d
    *(bytes<0>*)<sym> = t290;

    // 0x141ce86f5: add ecx, r11d
    *(bytes<0>*)<sym> = t291;

    // 0x141ce86fa: and ebx, edi
    *(bytes<0>*)<sym> = t292;

    // 0x141ce86ff: cmp r10d, ebx
    *(bytes<0>*)<sym> = t293;

    // 0x141ce8709: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t294;

    // 0x141ce8714: and r10d, r14d
    *(bytes<0>*)<sym> = t295;

    // 0x141ce8717: or r10d, r15d
    *(bytes<0>*)<sym> = t296;

    // 0x141ce871a: add r10d, r9d
    *(bytes<0>*)<sym> = t297;

    // 0x141ce871d: add esi, eax
    *(bytes<0>*)<sym> = t298;

    // 0x141ce871f: add esi, 0x7fffff8
    *(bytes<0>*)<sym> = t299;

    // 0x141ce8725: and esi, edi
    *(bytes<0>*)<sym> = t300;

    // 0x141ce872a: cmp r8d, esi
    *(bytes<0>*)<sym> = t301;

    // 0x141ce8731: lea esi, [r11 + rcx]
    *(bytes<0>*)<sym> = t302;

    // 0x141ce8735: dec esi
    *(bytes<0>*)<sym> = t303;

    // 0x141ce8737: and esi, edi
    *(bytes<0>*)<sym> = t304;

    // 0x141ce8739: cmp ebx, esi
    *(bytes<0>*)<sym> = t305;

    // 0x141ce8763: mov edi, eax
    *(bytes<0>*)<sym> = t306;

    // 0x141ce8765: xor edi, r9d
    *(bytes<0>*)<sym> = t307;

    // 0x141ce877f: movzx ecx, r11b
    *(bytes<0>*)<sym> = t308;
    *(bytes<0>*)<sym> = t309;

    // 0x141ce8783: lea r11d, [rcx + r10]
    *(bytes<0>*)<sym> = t310;

    // 0x141ce8787: dec r11d
    *(bytes<0>*)<sym> = t311;

    // 0x141ce8791: shr r11d, 9
    *(bytes<0>*)<sym> = t312;

    // 0x141ce8795: and r11d, 1
    *(bytes<0>*)<sym> = t313;

    // 0x141ce8799: mov ebx, eax
    *(bytes<0>*)<sym> = t306;

    // 0x141ce8895: movzx ecx, al
    *(bytes<0>*)<sym> = t314;
    *(bytes<0>*)<sym> = t315;

    // 0x141ce8898: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t316;
    *(uint8_t*)0x7fff001fedda = t317;
    *(uint8_t*)0x7fff001fedd9 = t318;
    *(uint32_t*)0x7fff001fedd8 = v8667;

    // 0x141ce88a1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8679;

    // 0x141ce88a9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8697;

    // 0x141ce897f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8937;

    // 0x141ce89cc: cmp r9, rcx
    *(bytes<0>*)<sym> = t319;

    // 0x141ce8b2a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9436;

    // 0x141ce8b52: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9478;

    // 0x141ce8b8d: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x2d;
    *(uint8_t*)0x7fff001fed76 = 0x88;
    *(uint8_t*)0x7fff001fed75 = 0x35;
    *(uint8_t*)0x7fff001fed74 = 0x17;
    *(uint8_t*)0x7fff001fed73 = 0x8e;
    *(uint8_t*)0x7fff001fed72 = 0x26;
    *(uint8_t*)0x7fff001fed71 = 0x7a;
    *(uint64_t*)0x7fff001fed70 = v9549;

    // 0x141ce8bce: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x3b;
    *(uint8_t*)0x7fff001fedee = 0x8f;
    *(uint8_t*)0x7fff001feded = 0x5c;
    *(uint8_t*)0x7fff001fedec = 0x64;
    *(uint8_t*)0x7fff001fedeb = 0xb0;
    *(uint8_t*)0x7fff001fedea = 0xb9;
    *(uint8_t*)0x7fff001fede9 = 0xe;
    *(uint64_t*)0x7fff001fede8 = v9641;

    // 0x141ce8bee: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xe2;
    *(uint8_t*)0x7fff001fed96 = 0xd7;
    *(uint8_t*)0x7fff001fed95 = 0x10;
    *(uint8_t*)0x7fff001fed94 = 0x34;
    *(uint8_t*)0x7fff001fed93 = 0xc4;
    *(uint8_t*)0x7fff001fed92 = 0x38;
    *(uint8_t*)0x7fff001fed91 = 0xc4;
    *(uint64_t*)0x7fff001fed90 = v9680;

    // 0x141ce8c0d: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v9713;

    // 0x141ce8c19: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9734;

    // 0x141ce8c43: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xfe;
    *(uint8_t*)0x7fff001fed33 = 0xbf;
    *(uint8_t*)0x7fff001fed32 = 0xcc;
    *(uint8_t*)0x7fff001fed31 = 0xbd;
    *(uint64_t*)0x7fff001fed30 = v9709;

    // 0x141ce8c78: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9810;

    // 0x141ce8c8d: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9834;

    // 0x141ce8cad: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9857;

    // 0x141ce8cb8: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9880;

    // 0x141ce8cd3: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9907;

    // 0x141ce8cee: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9940;

    // 0x141ce8d09: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9973;

    // 0x141ce8d9c: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = 0x3b;
    *(uint8_t*)0x7fff001fee46 = 0x8f;
    *(uint8_t*)0x7fff001fee45 = 0x5c;
    *(uint8_t*)0x7fff001fee44 = 0x64;
    *(uint8_t*)0x7fff001fee43 = 0xb0;
    *(uint8_t*)0x7fff001fee42 = 0xb9;
    *(uint8_t*)0x7fff001fee41 = 0xe;
    *(uint64_t*)0x7fff001fee40 = v10171;

    // 0x141ce8d9f: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x33;
    *(uint8_t*)0x7fff001fee49 = 0x42;
    *(uint64_t*)0x7fff001fee48 = v10161;

    // 0x141ce8dc8: movzx edx, dl
    *(bytes<0>*)<sym> = t320;
    *(bytes<0>*)<sym> = t321;

    // 0x141ce8dcb: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t322;
    *(uint8_t*)0x7fff001fed66 = t323;
    *(uint8_t*)0x7fff001fed65 = t324;
    *(uint8_t*)0x7fff001fed64 = t325;
    *(uint8_t*)0x7fff001fed63 = t326;
    *(uint8_t*)0x7fff001fed62 = t327;
    *(uint8_t*)0x7fff001fed61 = t328;
    *(uint64_t*)0x7fff001fed60 = v10222;

    // 0x141ce8dea: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xfe;
    *(uint8_t*)0x7fff001fee1e = 0x35;
    *(uint8_t*)0x7fff001fee1d = 0x73;
    *(uint8_t*)0x7fff001fee1c = 0x3f;
    *(uint8_t*)0x7fff001fee1b = 0x51;
    *(uint8_t*)0x7fff001fee1a = 0xdf;
    *(uint8_t*)0x7fff001fee19 = 0x71;
    *(uint64_t*)0x7fff001fee18 = v10252;

    // 0x141ce8dff: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10281;

    // 0x141ce8e0a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10308;

    // 0x141ce8e27: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10327;

    // 0x141ce8e99: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10456;

    // 0x141ce8ed2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10533;

    // 0x141ce8f20: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10615;

    // 0x141ce8f44: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10666;

    // 0x141ce8f4c: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10681;

    // 0x141ce8fa7: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t329;
    *(uint8_t*)0x7fff001feece = t330;
    *(uint8_t*)0x7fff001feecd = t331;
    *(uint8_t*)0x7fff001feecc = t332;
    *(uint8_t*)0x7fff001feecb = t333;
    *(uint8_t*)0x7fff001feeca = t334;
    *(uint8_t*)0x7fff001feec9 = t335;
    *(uint64_t*)0x7fff001feec8 = v10759;

    // 0x141ce8fdc: mov qword ptr [r10 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10820;

    // 0x141ce8fea: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t336;
    *(uint8_t*)0x7fff001fef2e = t337;
    *(uint8_t*)0x7fff001fef2d = t338;
    *(uint8_t*)0x7fff001fef2c = t339;
    *(uint8_t*)0x7fff001fef2b = t340;
    *(uint8_t*)0x7fff001fef2a = t341;
    *(uint8_t*)0x7fff001fef29 = t342;
    *(uint64_t*)0x7fff001fef28 = v10839;

    // 0x141ce9007: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xfe;
    *(uint8_t*)0x7fff001fef36 = 0x35;
    *(uint8_t*)0x7fff001fef35 = 0x73;
    *(uint8_t*)0x7fff001fef34 = 0x3f;
    *(uint8_t*)0x7fff001fef33 = 0x51;
    *(uint8_t*)0x7fff001fef32 = 0xdf;
    *(uint8_t*)0x7fff001fef31 = 0x71;
    *(uint64_t*)0x7fff001fef30 = v10884;

    // 0x141ce9041: mov qword ptr [r10 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10933;

    // 0x141ce9072: mov qword ptr [r10 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t343;
    *(uint8_t*)0x7fff001fef9e = t344;
    *(uint8_t*)0x7fff001fef9d = t345;
    *(uint8_t*)0x7fff001fef9c = t346;
    *(uint8_t*)0x7fff001fef9b = t347;
    *(uint8_t*)0x7fff001fef9a = t348;
    *(uint8_t*)0x7fff001fef99 = t349;
    *(uint64_t*)0x7fff001fef98 = v10975;

    // 0x141ce908e: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
    *(uint64_t*)0x7fff001fefb0 = v10996;

    // 0x141ce90b7: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc6;
    *(uint8_t*)0x7fff001fefde = 0x5d;
    *(uint8_t*)0x7fff001fefdd = 0x49;
    *(uint8_t*)0x7fff001fefdc = 0x8a;
    *(uint8_t*)0x7fff001fefdb = 0x1f;
    *(uint8_t*)0x7fff001fefda = 0x42;
    *(uint8_t*)0x7fff001fefd9 = 0x1c;
    *(uint64_t*)0x7fff001fefd8 = v11057;

    // 0x1403f97f3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1403f97f8;

    // 0x1403f9800: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1403f9804;

    // 0xfe35733f51df83f5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = 0xc4;
```
