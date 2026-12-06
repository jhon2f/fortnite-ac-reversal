# Devirtualized pseudocode — chain driver_1403e2abc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e2abc` |
| seed | `0x47e3fbf3478f8747` |
| insns_emulated | `3455` |
| expected_insns | `869` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd8c4ef812ce86f2e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 859 |
| raw mem_writes | 6027 |
| stmts after lifting | 1976 |
| constant-only writes before fold | 1254 |
| constant-only writes after fold  | 1254 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.73 |

## Final register state (meta.final_regs)

```
   rax = 0xe975efdd1c8f1a34
   rcx = 0x82beaab998b4d6f8
   rdx = 0xd8c4ef812ce85bac
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd8c4ef812ce86f30
```

## CSE common sub-expressions

```
    t1 = (v3005 ^ v3003)
    t2 = (v3007 * v3003)
    t3 = (v3018 >> 0x3c)
    t4 = (v3044 >> 0x20)
    t5 = zext<?>(v3055)
    t6 = (v3048 >> (zext<64>(extract<7:0>(v3020)) & 0x3f))
    t7 = (v3058 ^ v3014)
    t8 = (v3074 ^ v3072)
    t9 = (v3078 * v3072)
   t10 = (v3089 >> 0x3c)
   t11 = (v3098 >> 0x20)
   t12 = zext<?>(v3109)
   t13 = (v3102 >> (zext<64>(extract<7:0>(v3091)) & 0x3f))
   t14 = (v3065 * v3003)
   t15 = (v3112 ^ v3085)
   t16 = (v3123 * v3072)
   t17 = (v3130 ^ v3119)
   t18 = (v3143 ^ v3141)
   t19 = (v3145 * v3141)
   t20 = (v3156 >> 0x3c)
   t21 = (v3165 >> 0x20)
   t22 = zext<?>(v3176)
   t23 = (v3169 >> (zext<64>(extract<7:0>(v3158)) & 0x3f))
   t24 = (v3186 + v3134)
   t25 = (v3179 ^ v3152)
   t26 = (v3196 * v3141)
   t27 = (v3203 ^ v3119)
   t28 = (v3216 ^ v3214)
   t29 = (v3229 * v3214)
   t30 = (v3240 >> 0x3c)
   t31 = (v3249 >> 0x20)
   t32 = zext<?>(v3260)
   t33 = (v3253 >> (zext<64>(extract<7:0>(v3242)) & 0x3f))
   t34 = (v3270 ^ v3207)
   t35 = (v3263 ^ v3236)
   t36 = (v3279 * v3214)
   t37 = (v3286 ^ v3119)
   t38 = (v3297 ^ v3290)
   t39 = (v3299 | v3272)
   t40 = concat(0x0, ((v3318 == 1) ? 0x1 : 0x0))
   t41 = (v3324 ^ v3322)
   t42 = (v3326 * v3322)
   t43 = (v3337 >> 0x3c)
   t44 = (v3346 >> 0x20)
   t45 = zext<?>(v3357)
   t46 = (v3350 >> (zext<64>(extract<7:0>(v3339)) & 0x3f))
   t47 = (v3360 ^ v3333)
   t48 = (v3367 * v3322)
   t49 = (v3374 ^ v3119)
   t50 = concat(0x0, ((v3400 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3464)
   t52 = (v3188 * v3472)
   t53 = (v3688 - v3638)
   t54 = (v3911 - v3903)
   t55 = (v3980 + v3913)
   t56 = (v4391 - v4383)
   t57 = (v4401 + v4393)
   t58 = (v4706 - v4693)
   t59 = (v4929 - v4680)
   t60 = (v4955 + v4947)
   t61 = (v5345 - v4383)
   t62 = (v5379 + v5371)
   t63 = (v4693 + v5391)
   t64 = (v5428 + v5420)
   t65 = (v5463 & v5465)
   t66 = (v5467 + v5467)
   t67 = (v5482 + v5465)
   t68 = (v5484 - v5474)
   t69 = (v5504 & v5502)
   t70 = (v5492 & v5502)
   t71 = (v5520 >> 0x29)
   t72 = (v5465 >> 0x28)
   t73 = zext<?>(v5536)
   t74 = zext<?>(v5552)
   t75 = (v5494 & v5502)
   t76 = zext<?>(v5576)
   t77 = zext<?>(v5634)
   t78 = (v5635 << 0x29)
   t79 = (v5643 | v5561)
   t80 = (v5585 - v5650)
   t81 = (v5789 - v5650)
   t82 = (v5587 - v5902)
   t83 = concat(extract<63:8>(v5843), 0x1)
   t84 = concat(extract<63:8>(v5843), 0x93)
   t85 = (v5974 + v5902)
   t86 = concat(extract<63:8>(v5913), 0x1)
   t87 = (v6159 * v6161)
   t88 = (v6167 + v6163)
   t89 = (v6208 - v6206)
   t90 = (v6555 * v6161)
   t91 = (v6557 + v6561)
   t92 = (v6781 + v6773)
   t93 = (v6797 + v6789)
   t94 = (v6781 + v6811)
   t95 = (v6839 + v6831)
   t96 = (v6893 + v6885)
   t97 = (v6895 + v5444)
   t98 = (v7051 * v7049)
   t99 = (v7057 >> 0x20)
  t100 = (v7066 >> 0x3c)
  t101 = (v7059 >> (zext<64>(extract<7:0>(v7068)) & 0x3f))
  t102 = (v7075 ^ v7053)
  t103 = (v7082 * v7049)
  t104 = (v7089 ^ v7047)
  t105 = concat(extract<63:8>(v6987), 0x0)
  t106 = (v7104 * v7093)
  t107 = (v7110 ^ v7047)
  t108 = (v7112 ^ v7106)
  t109 = (v7126 * v7093)
  t110 = (v7132 - v7128)
  t111 = extract<63:56>(v2048)
  t112 = extract<55:48>(v2048)
  t113 = extract<47:40>(v2048)
  t114 = extract<39:32>(v2048)
  t115 = extract<31:24>(v2048)
  t116 = extract<23:16>(v2048)
  t117 = extract<15:8>(v2048)
  t118 = extract<63:56>(v2050)
  t119 = extract<55:48>(v2050)
  t120 = extract<47:40>(v2050)
  t121 = extract<39:32>(v2050)
  t122 = extract<31:24>(v2050)
  t123 = extract<23:16>(v2050)
  t124 = extract<15:8>(v2050)
  t125 = extract<63:56>(v2054)
  t126 = extract<55:48>(v2054)
  t127 = extract<47:40>(v2054)
  t128 = extract<39:32>(v2054)
  t129 = extract<31:24>(v2054)
  t130 = extract<23:16>(v2054)
  t131 = extract<15:8>(v2054)
  t132 = extract<63:56>(v2058)
  t133 = extract<55:48>(v2058)
  t134 = extract<47:40>(v2058)
  t135 = extract<39:32>(v2058)
  t136 = extract<31:24>(v2058)
  t137 = extract<23:16>(v2058)
  t138 = extract<15:8>(v2058)
  t139 = extract<63:56>(v2056)
  t140 = extract<55:48>(v2056)
  t141 = extract<47:40>(v2056)
  t142 = extract<39:32>(v2056)
  t143 = extract<31:24>(v2056)
  t144 = extract<23:16>(v2056)
  t145 = extract<15:8>(v2056)
  t146 = extract<63:56>(v2051)
  t147 = extract<55:48>(v2051)
  t148 = extract<47:40>(v2051)
  t149 = extract<39:32>(v2051)
  t150 = extract<31:24>(v2051)
  t151 = extract<23:16>(v2051)
  t152 = extract<15:8>(v2051)
  t153 = extract<63:56>(v2053)
  t154 = extract<55:48>(v2053)
  t155 = extract<47:40>(v2053)
  t156 = extract<39:32>(v2053)
  t157 = extract<31:24>(v2053)
  t158 = extract<23:16>(v2053)
  t159 = extract<15:8>(v2053)
  t160 = extract<63:56>(v2055)
  t161 = extract<55:48>(v2055)
  t162 = extract<47:40>(v2055)
  t163 = extract<39:32>(v2055)
  t164 = extract<31:24>(v2055)
  t165 = extract<23:16>(v2055)
  t166 = extract<15:8>(v2055)
  t167 = extract<63:56>(v2057)
  t168 = extract<55:48>(v2057)
  t169 = extract<47:40>(v2057)
  t170 = extract<39:32>(v2057)
  t171 = extract<31:24>(v2057)
  t172 = extract<23:16>(v2057)
  t173 = extract<15:8>(v2057)
  t174 = extract<63:56>(v2403)
  t175 = extract<55:48>(v2403)
  t176 = extract<47:40>(v2403)
  t177 = extract<39:32>(v2403)
  t178 = extract<31:24>(v2403)
  t179 = extract<23:16>(v2403)
  t180 = extract<15:8>(v2403)
  t181 = extract<63:56>(v2059)
  t182 = extract<55:48>(v2059)
  t183 = extract<47:40>(v2059)
  t184 = extract<39:32>(v2059)
  t185 = extract<31:24>(v2059)
  t186 = extract<23:16>(v2059)
  t187 = extract<15:8>(v2059)
  t188 = extract<63:56>(v2049)
  t189 = extract<55:48>(v2049)
  t190 = extract<47:40>(v2049)
  t191 = extract<39:32>(v2049)
  t192 = extract<31:24>(v2049)
  t193 = extract<23:16>(v2049)
  t194 = extract<15:8>(v2049)
  t195 = extract<31:0>(v3020)
  t196 = extract<31:0>(v3091)
  t197 = extract<31:0>(v3158)
  t198 = extract<63:56>(v3076)
  t199 = extract<55:48>(v3076)
  t200 = extract<47:40>(v3076)
  t201 = extract<39:32>(v3076)
  t202 = extract<31:24>(v3076)
  t203 = extract<23:16>(v3076)
  t204 = extract<15:8>(v3076)
  t205 = extract<31:0>(v3242)
  t206 = extract<31:0>(v3339)
  t207 = (v3378 - v3385)
  t208 = (extract<31:0>(v3406) & extract<31:0>(v3320))
  t209 = extract<63:56>(v3465)
  t210 = extract<55:48>(v3465)
  t211 = extract<47:40>(v3465)
  t212 = extract<39:32>(v3465)
  t213 = extract<31:24>(v3464)
  t214 = extract<23:16>(v3464)
  t215 = extract<15:8>(v3464)
  t216 = extract<63:56>(v4383)
  t217 = extract<55:48>(v4383)
  t218 = extract<47:40>(v4383)
  t219 = extract<39:32>(v4383)
  t220 = extract<31:24>(v4383)
  t221 = extract<23:16>(v4383)
  t222 = extract<15:8>(v4383)
  t223 = extract<63:56>(v5444)
  t224 = extract<55:48>(v5444)
  t225 = extract<47:40>(v5444)
  t226 = extract<39:32>(v5444)
  t227 = extract<31:24>(v5444)
  t228 = extract<23:16>(v5444)
  t229 = extract<15:8>(v5444)
  t230 = (extract<31:0>(v5529) & 0x7170f3)
  t231 = (v5513 - v5506)
  t232 = (extract<31:0>(v5522) + zext<?>(v5546))
  t233 = (v5513 - v5561)
  t234 = (v5552 - (v5536 + zext<?>(v5570)))
  t235 = extract<63:56>(v5589)
  t236 = extract<55:48>(v5589)
  t237 = extract<47:40>(v5589)
  t238 = extract<39:32>(v5589)
  t239 = extract<31:24>(v5589)
  t240 = extract<23:16>(v5589)
  t241 = extract<15:8>(v5589)
  t242 = extract<63:56>(v5602)
  t243 = extract<55:48>(v5602)
  t244 = extract<47:40>(v5602)
  t245 = extract<39:32>(v5602)
  t246 = extract<31:24>(v5602)
  t247 = extract<23:16>(v5602)
  t248 = extract<15:8>(v5602)
  t249 = (v5576 + 0x78b879)
  t250 = extract<63:56>(v6053)
  t251 = extract<55:48>(v6053)
  t252 = extract<47:40>(v6053)
  t253 = extract<39:32>(v6053)
  t254 = extract<31:24>(v6053)
  t255 = extract<23:16>(v6053)
  t256 = extract<15:8>(v6053)
  t257 = extract<63:56>(v5913)
  t258 = extract<55:48>(v5913)
  t259 = extract<47:40>(v5913)
  t260 = extract<39:32>(v5913)
  t261 = extract<31:24>(v5913)
  t262 = extract<23:16>(v5913)
  t263 = extract<15:8>(v5913)
  t264 = extract<63:56>(v5978)
  t265 = extract<55:48>(v5978)
  t266 = extract<47:40>(v5978)
  t267 = extract<39:32>(v5978)
  t268 = extract<31:24>(v5978)
  t269 = extract<23:16>(v5978)
  t270 = extract<15:8>(v5978)
  t271 = extract<63:56>(v6222)
  t272 = extract<55:48>(v6222)
  t273 = extract<47:40>(v6222)
  t274 = extract<39:32>(v6222)
  t275 = extract<31:24>(v6222)
  t276 = extract<23:16>(v6222)
  t277 = extract<15:8>(v6222)
  t278 = extract<63:56>(v6957)
  t279 = extract<55:48>(v6957)
  t280 = extract<47:40>(v6957)
  t281 = extract<39:32>(v6957)
  t282 = extract<31:24>(v6957)
  t283 = extract<23:16>(v6957)
  t284 = extract<15:8>(v6957)
  t285 = extract<63:56>(v6987)
  t286 = extract<55:48>(v6987)
  t287 = extract<47:40>(v6987)
  t288 = extract<39:32>(v6987)
  t289 = extract<31:24>(v6987)
  t290 = extract<23:16>(v6987)
  t291 = extract<15:8>(v6987)
  t292 = extract<7:0>(v7128)
  t293 = (0x2 * extract<7:0>(v7128))
  t294 = (0x3 * extract<7:0>(v7128))
  t295 = (0x4 * extract<7:0>(v7128))
  t296 = (0x5 * extract<7:0>(v7128))
  t297 = (0x6 * extract<7:0>(v7128))
  t298 = (0x7 * extract<7:0>(v7128))
  t299 = (0x8 * extract<7:0>(v7128))
  t300 = (0x9 * extract<7:0>(v7128))
  t301 = (0xa * extract<7:0>(v7128))
  t302 = (0xb * extract<7:0>(v7128))
  t303 = (0xc * extract<7:0>(v7128))
  t304 = (0xd * extract<7:0>(v7128))
  t305 = (0xe * extract<7:0>(v7128))
  t306 = (0xf * extract<7:0>(v7128))
  t307 = (0x10 * extract<7:0>(v7128))
  t308 = (0x11 * extract<7:0>(v7128))
  t309 = (0x12 * extract<7:0>(v7128))
  t310 = (0x13 * extract<7:0>(v7128))
  t311 = (0x14 * extract<7:0>(v7128))
  t312 = (0x15 * extract<7:0>(v7128))
  t313 = (0x16 * extract<7:0>(v7128))
  t314 = (0x17 * extract<7:0>(v7128))
  t315 = (0x18 * extract<7:0>(v7128))
  t316 = (0x19 * extract<7:0>(v7128))
  t317 = (0x1a * extract<7:0>(v7128))
  t318 = (0x1b * extract<7:0>(v7128))
  t319 = (0x1c * extract<7:0>(v7128))
  t320 = (0x1d * extract<7:0>(v7128))
  t321 = (0x1e * extract<7:0>(v7128))
  t322 = (0x1f * extract<7:0>(v7128))
  t323 = (0x20 * extract<7:0>(v7128))
  t324 = (0x21 * extract<7:0>(v7128))
  t325 = (0x22 * extract<7:0>(v7128))
  t326 = (0x23 * extract<7:0>(v7128))
  t327 = (0x24 * extract<7:0>(v7128))
  t328 = (0x25 * extract<7:0>(v7128))
  t329 = (0x26 * extract<7:0>(v7128))
  t330 = (0x27 * extract<7:0>(v7128))
  t331 = (0x28 * extract<7:0>(v7128))
  t332 = (0x29 * extract<7:0>(v7128))
  t333 = (0x2a * extract<7:0>(v7128))
  t334 = (0x2b * extract<7:0>(v7128))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141765976: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415f0f83: mov rbp, rsp
    rbp = v2809;

    // 0x1415f0f8d: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x1415f0f95: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1415f0fa4: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1415f0fb3: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x1415f100e: add rdi, rax
    rdi = v2914;

    // 0x1415f1040: mov r9, r10
    r9 = v2831;

    // 0x1415f1043: xor r9, r8
    r9 = t1;

    // 0x1415f1046: imul r9, r8
    r9 = t2;

    // 0x1415f104a: mov rdx, r9
    rdx = v3014;

    // 0x1415f104d: shr rdx, 0x3c
    rdx = t3;

    // 0x1415f1058: mov rdi, r9
    rdi = v3014;

    // 0x1415f105d: shr rdi, cl
    rdi = t4;

    // 0x1415f1060: mov ecx, edx
    rcx = t5;

    // 0x1415f1062: shr rdi, cl
    rdi = t6;

    // 0x1415f1065: xor rdi, r9
    rdi = t7;

    // 0x1415f1072: mov r11, r10
    r11 = v2831;

    // 0x1415f1075: mov r14, r10
    r14 = v2831;

    // 0x1415f1078: xor r11, r9
    r11 = t8;

    // 0x1415f107b: imul r11, r9
    r11 = t9;

    // 0x1415f107f: mov rdx, r11
    rdx = v3085;

    // 0x1415f1082: shr rdx, 0x3c
    rdx = t10;

    // 0x1415f1086: mov r10, r11
    r10 = v3085;

    // 0x1415f108b: shr r10, cl
    r10 = t11;

    // 0x1415f108e: mov ecx, edx
    rcx = t12;

    // 0x1415f1090: shr r10, cl
    r10 = t13;

    // 0x1415f1093: imul rdi, r8
    rdi = t14;

    // 0x1415f1097: xor r10, r11
    r10 = t15;

    // 0x1415f109a: imul r10, r9
    r10 = t16;

    // 0x1415f109e: xor r10, rdi
    r10 = t17;

    // 0x1415f10ab: mov rbx, r14
    rbx = v3076;

    // 0x1415f10ae: xor rbx, r11
    rbx = t18;

    // 0x1415f10b1: imul rbx, r11
    rbx = t19;

    // 0x1415f10b5: mov rdx, rbx
    rdx = v3152;

    // 0x1415f10b8: shr rdx, 0x3c
    rdx = t20;

    // 0x1415f10bc: mov r9, rbx
    r9 = v3152;

    // 0x1415f10c1: shr r9, cl
    r9 = t21;

    // 0x1415f10c4: mov ecx, edx
    rcx = t22;

    // 0x1415f10c6: shr r9, cl
    r9 = t23;

    // 0x1415f10d3: add r8, r10
    r8 = t24;

    // 0x1415f10d6: xor r9, rbx
    r9 = t25;

    // 0x1415f10d9: imul r9, r11
    r9 = t26;

    // 0x1415f10dd: xor r9, rdi
    r9 = t27;

    // 0x1415f10ea: mov r11, r14
    r11 = v3076;

    // 0x1415f10f1: xor r11, r10
    r11 = t28;

    // 0x1415f10f4: imul r11, r10
    r11 = t29;

    // 0x1415f10f8: mov rdx, r11
    rdx = v3236;

    // 0x1415f10fb: shr rdx, 0x3c
    rdx = t30;

    // 0x1415f10ff: mov rbx, r11
    rbx = v3236;

    // 0x1415f1104: shr rbx, cl
    rbx = t31;

    // 0x1415f1107: mov ecx, edx
    rcx = t32;

    // 0x1415f1109: shr rbx, cl
    rbx = t33;

    // 0x1415f1116: xor rcx, r9
    rcx = t34;

    // 0x1415f1119: xor rbx, r11
    rbx = t35;

    // 0x1415f111c: imul rbx, r10
    rbx = t36;

    // 0x1415f1120: xor rbx, rdi
    rbx = t37;

    // 0x1415f112d: xor rdx, rbx
    rdx = t38;

    // 0x1415f1132: or rdx, rcx
    rdx = t39;

    // 0x1415f1135: sete bl
    rbx = t40;

    // 0x1415f1142: mov r10, r14
    r10 = v3076;

    // 0x1415f1145: xor r10, r9
    r10 = t41;

    // 0x1415f1148: imul r10, r9
    r10 = t42;

    // 0x1415f114c: mov rdx, r10
    rdx = v3333;

    // 0x1415f114f: shr rdx, 0x3c
    rdx = t43;

    // 0x1415f1153: mov r11, r10
    r11 = v3333;

    // 0x1415f1158: shr r11, cl
    r11 = t44;

    // 0x1415f115b: mov ecx, edx
    rcx = t45;

    // 0x1415f115d: shr r11, cl
    r11 = t46;

    // 0x1415f1160: xor r11, r10
    r11 = t47;

    // 0x1415f1163: imul r11, r9
    r11 = t48;

    // 0x1415f1167: xor r11, rdi
    r11 = t49;

    // 0x1415f1179: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x1415f1181: sete cl
    rcx = t50;

    // 0x1415f1184: mov r9, rcx
    r9 = v3404;

    // 0x1415f1191: mov r11, rsi
    r11 = v3402;

    // 0x1415f119b: mov rdx, r11
    rdx = v3419;

    // 0x1415f11a9: mov rdi, r11
    rdi = v3419;

    // 0x1415f11b6: and r9d, ebx
    r9 = t51;

    // 0x1415f11b9: mov r13, r9
    r13 = v3465;

    // 0x1415f11cd: mov r14, rsi
    r14 = v3402;

    // 0x1415f11d7: mov rdx, r14
    rdx = v3496;

    // 0x1415f11de: mov r9, r14
    r9 = v3496;

    // 0x1415f11e8: shr r9, cl
    r9 = v3513;

    // 0x1415f1206: mov r11, rsi
    r11 = v3402;

    // 0x1415f1210: mov rdx, r11
    rdx = v3569;

    // 0x1415f1217: mov rbx, r11
    rbx = v3569;

    // 0x1415f1248: imul r8, r13
    r8 = t52;

    // 0x1415f125c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2901;

    // 0x1415f1271: sub rdi, r8
    rdi = t53;

    // 0x1415f128c: mov r11, rsi
    r11 = v3402;

    // 0x1415f1296: mov rdx, r11
    rdx = v3733;

    // 0x1415f129d: mov r14, r11
    r14 = v3733;

    // 0x1415f12c9: mov r13, rdx
    r13 = v3808;

    // 0x1415f12dd: mov rdx, rsi
    rdx = v3821;

    // 0x1415f12e4: mov r11, rsi
    r11 = v3821;

    // 0x1415f130f: add rdi, r8
    rdi = v3638;

    // 0x1415f1312: mov r10, r11
    r10 = v3885;

    // 0x1415f1315: sub r10, rdi
    r10 = t54;

    // 0x1415f1318: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1415f132a: mov r14, rcx
    r14 = v3921;

    // 0x1415f132d: mov r9, rcx
    r9 = v3921;

    // 0x1415f1330: xor r14, rbx
    r14 = v3923;

    // 0x1415f1337: mov rdx, r14
    rdx = v3936;

    // 0x1415f133e: mov r8, r14
    r8 = v3936;

    // 0x1415f1359: add r12, r10
    r12 = t55;

    // 0x1415f136d: mov rbx, r9
    rbx = v3927;

    // 0x1415f1370: xor rbx, r10
    rbx = v4001;

    // 0x1415f1377: mov rdx, rbx
    rdx = v4012;

    // 0x1415f137e: mov r14, rbx
    r14 = v4012;

    // 0x1415f13a2: mov r11, rcx
    r11 = v4065;

    // 0x1415f13b6: mov rbx, r9
    rbx = v3927;

    // 0x1415f13b9: xor rbx, r10
    rbx = v4085;

    // 0x1415f13c0: mov rdx, rbx
    rdx = v4096;

    // 0x1415f13c7: mov r14, rbx
    r14 = v4096;

    // 0x1415f13f6: mov rcx, r11
    rcx = v4072;

    // 0x1415f140c: mov r11, r9
    r11 = v3927;

    // 0x1415f1416: mov r10, r9
    r10 = v3927;

    // 0x1415f1419: xor r10, rsi
    r10 = v4189;

    // 0x1415f1420: mov rdx, r10
    rdx = v4213;

    // 0x1415f1427: mov r14, r10
    r14 = v4213;

    // 0x1415f145f: mov r9, rdx
    r9 = v4290;

    // 0x1415f1470: mov r10, r11
    r10 = v4191;

    // 0x1415f1473: xor r10, rsi
    r10 = v4310;

    // 0x1415f147a: mov rdx, r10
    rdx = v4321;

    // 0x1415f1481: mov r11, r10
    r11 = v4321;

    // 0x1415f149f: add r12, rdi
    r12 = v3903;

    // 0x1415f14a2: mov rax, r11
    rax = v4365;

    // 0x1415f14a5: sub rax, r12
    rax = t56;

    // 0x1415f14b2: add rbx, rax
    rbx = t57;

    // 0x1415f14c3: mov r15, qword ptr [rbp - 0x58]
    r15 = v2859;

    // 0x1415f14df: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x1415f14e3: mov rax, qword ptr [rax + 0x1a8]
    rax = v2755;

    // 0x1415f14f4: mov rdi, rax
    rdi = v4445;

    // 0x1415f14f7: mov r9, rax
    r9 = v4445;

    // 0x1415f1501: mov rdx, rdi
    rdx = v4460;

    // 0x1415f150b: mov r11, r15
    r11 = v4417;

    // 0x1415f1512: mov r8, rdi
    r8 = v4460;

    // 0x1415f1529: mov r15, r9
    r15 = v4451;

    // 0x1415f1533: mov rdx, r15
    rdx = v4523;

    // 0x1415f153a: mov r10, r15
    r10 = v4523;

    // 0x1415f1562: mov rdi, r9
    rdi = v4451;

    // 0x1415f156c: mov rdx, rdi
    rdx = v4596;

    // 0x1415f1573: mov r14, rdi
    r14 = v4596;

    // 0x1415f15b1: mov r11, r12
    r11 = v4383;

    // 0x1415f15b8: lea r14, [r12 + rbx]
    r14 = v4383;

    // 0x1415f15ca: sub r12, r14
    r12 = t58;

    // 0x1415f15f1: mov r15, r9
    r15 = v4451;

    // 0x1415f15fb: mov rdx, r15
    rdx = v4764;

    // 0x1415f1602: mov r13, r15
    r13 = v4764;

    // 0x1415f1648: mov r10, r9
    r10 = v4451;

    // 0x1415f1652: mov rdx, r10
    rdx = v4867;

    // 0x1415f1659: mov rdi, r10
    rdi = v4867;

    // 0x1415f1677: mov rcx, rdi
    rcx = v4911;

    // 0x1415f167a: sub rcx, r11
    rcx = t59;

    // 0x1415f167d: sub rcx, rbx
    rcx = v4931;

    // 0x1415f1680: sub rcx, r12
    rcx = v4939;

    // 0x1415f168d: add r13, rcx
    r13 = t60;

    // 0x1415f169a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3402;

    // 0x1415f169e: mov r8, rdi
    r8 = v4967;

    // 0x1415f16a8: mov rdx, r8
    rdx = v4978;

    // 0x1415f16af: mov r10, r8
    r10 = v4978;

    // 0x1415f16c9: mov rdx, rdi
    rdx = v4967;

    // 0x1415f16d3: mov r9, rdx
    r9 = v5029;

    // 0x1415f16da: mov r8, rdx
    r8 = v5029;

    // 0x1415f1700: mov r9, rdi
    r9 = v4967;

    // 0x1415f170a: mov rdx, r9
    rdx = v5095;

    // 0x1415f1711: mov r11, r9
    r11 = v5095;

    // 0x1415f1757: mov r9, rdi
    r9 = v4967;

    // 0x1415f1761: mov rdx, r9
    rdx = v5188;

    // 0x1415f1768: mov r11, r9
    r11 = v5188;

    // 0x1415f17a6: mov r11, rdi
    r11 = v5274;

    // 0x1415f17ad: mov r8, rdi
    r8 = v5274;

    // 0x1415f17cf: mov rax, r8
    rax = v5327;

    // 0x1415f17d2: sub rax, qword ptr [rbp - 0x28]
    rax = t61;

    // 0x1415f17d6: sub rax, qword ptr [rbp - 0x18]
    rax = v5347;

    // 0x1415f17da: sub rax, r12
    rax = v5355;

    // 0x1415f17dd: sub rax, r13
    rax = v5363;

    // 0x1415f17ea: add rcx, rax
    rcx = t62;

    // 0x1415f17ed: mov r9, qword ptr [rbp - 0x48]
    r9 = v2673;

    // 0x1415f17f1: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1415f17f8: add r14, rax
    r14 = t63;

    // 0x1415f17fb: add r14, r12
    r14 = v5404;

    // 0x1415f17fe: add r14, r13
    r14 = v5412;

    // 0x1415f180b: add rax, r14
    rax = t64;

    // 0x1415f1812: mov r8, rbx
    r8 = v5309;

    // 0x1415f1815: add rax, rcx
    rax = v5430;

    // 0x1415f1826: mov rax, qword ptr [rbp - 0x38]
    rax = v3076;

    // 0x1415f182a: and rcx, rax
    rcx = t65;

    // 0x1415f182d: add rcx, rcx
    rcx = t66;

    // 0x1415f183a: add rdi, rax
    rdi = t67;

    // 0x1415f183d: mov rsi, rdi
    rsi = v5484;

    // 0x1415f1840: sub rdi, rcx
    rdi = t68;

    // 0x1415f184d: mov r11, rax
    r11 = v5465;

    // 0x1415f1850: and r11, r10
    r11 = t69;

    // 0x1415f1853: and rsi, r10
    rsi = t70;

    // 0x1415f1856: mov rcx, rax
    rcx = v5465;

    // 0x1415f1859: shr rcx, 0x29
    rcx = t71;

    // 0x1415f185d: shr rax, 0x28
    rax = t72;

    // 0x1415f1861: and eax, 0x7170f3
    rax = t73;

    // 0x1415f1869: adc ecx, 0
    rcx = t74;

    // 0x1415f186c: and rdi, r10
    rdi = t75;

    // 0x1415f1872: sbb ecx, eax
    rcx = t76;

    // 0x1415f1874: mov r14, qword ptr [r9 + 8]
    r14 = v2048;

    // 0x1415f1878: mov rsi, qword ptr [r9 + 0xe8]
    rsi = v2051;

    // 0x1415f187f: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x1415f188a: mov rax, qword ptr [r9 + 0x170]
    rax = v2049;

    // 0x1415f1898: mov r10, qword ptr [r9 + 0x198]
    r10 = v2729;

    // 0x1415f18a9: mov rax, qword ptr [rbp - 0x20]
    rax = v2946;

    // 0x1415f18ad: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2984;

    // 0x1415f18b5: add ecx, 0x78b879
    rcx = t77;

    // 0x1415f18bb: shl rcx, 0x29
    rcx = t78;

    // 0x1415f18bf: or rcx, rdi
    rcx = t79;

    // 0x1415f18c2: sub r14, rcx
    r14 = t80;

    // 0x1415f18c5: mov r11, qword ptr [rbp - 0x98]
    r11 = v3856;

    // 0x1415f18cc: mov rdi, r11
    rdi = v5665;

    // 0x1415f18cf: or rdi, qword ptr [rbp - 0x68]
    rdi = v4290;

    // 0x1415f18d7: or rdi, qword ptr [rbp - 0x70]
    rdi = v3670;

    // 0x1415f18ec: mov r13, rbx
    r13 = v5698;

    // 0x1415f1921: sub r12, rcx
    r12 = t81;

    // 0x1415f1924: add r12, rax
    r12 = v5803;

    // 0x1415f1927: lea rbx, [rdi + rcx]
    rbx = v5650;

    // 0x1415f192b: sub r12, rdi
    r12 = v5811;

    // 0x1415f192e: sub r14, rdi
    r14 = v5657;

    // 0x1415f1931: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4716;

    // 0x1415f1939: add rbx, r12
    rbx = v5819;

    // 0x1415f193c: sub r14, r12
    r14 = v5829;

    // 0x1415f193f: mov rdi, r8
    rdi = v5442;

    // 0x1415f1946: mov r15, r8
    r15 = v5442;

    // 0x1415f1949: mov r12, qword ptr [rbp - 0x10]
    r12 = v4838;

    // 0x1415f194d: or r15, r12
    r15 = v5874;

    // 0x1415f1950: mov r8, qword ptr [rbp - 0x58]
    r8 = v2859;

    // 0x1415f1964: add r14, rbx
    r14 = v5843;

    // 0x1415f1967: sub rsi, r10
    rsi = t82;

    // 0x1415f196d: mov bl, byte ptr [rbp - 1]
    rbx = t83;

    // 0x1415f1970: or bl, cl
    rbx = t84;

    // 0x1415f197a: or r13, r12
    r13 = v5942;

    // 0x1415f1981: or r13, rdi
    r13 = v5949;

    // 0x1415f1984: imul r13, rsi
    r13 = v5921;

    // 0x1415f1988: add r13, r10
    r13 = t85;

    // 0x1415f1998: mov rdi, r8
    rdi = v5883;

    // 0x1415f199b: mov rax, qword ptr [rbp - 0xa0]
    rax = v3927;

    // 0x1415f19b2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4266;

    // 0x1415f19cd: mov r10, r11
    r10 = v5665;

    // 0x1415f19d7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5444;

    // 0x1415f19e9: setne r14b
    r14 = t86;

    // 0x1415f19ed: or r14b, r12b
    r14 = t86;

    // 0x1415f19f7: or r15, rdx
    r15 = v5837;

    // 0x1415f19fa: mov r11, rdx
    r11 = v5837;

    // 0x1415f19fd: or r14, r15
    r14 = v6099;

    // 0x1415f1a00: mov rcx, r15
    rcx = v6106;

    // 0x1415f1a03: imul r14, rbx
    r14 = v6009;

    // 0x1415f1a1e: mov rdx, r9
    rdx = v5389;

    // 0x1415f1a2b: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3465;

    // 0x1415f1a32: imul r13, r15
    r13 = t87;

    // 0x1415f1a40: add r14, r13
    r14 = t88;

    // 0x1415f1a43: mov rax, qword ptr [rbp - 0x70]
    rax = v3670;

    // 0x1415f1a4b: mov r9, qword ptr [rbp - 0x68]
    r9 = v4290;

    // 0x1415f1a4f: or rax, r9
    rax = v6183;

    // 0x1415f1a52: or rax, r10
    rax = v6044;

    // 0x1415f1a55: or rax, rcx
    rax = v6122;

    // 0x1415f1a58: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5589;

    // 0x1415f1a5c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5602;

    // 0x1415f1a63: sub rsi, rcx
    rsi = t89;

    // 0x1415f1a6a: add rax, rcx
    rax = v6206;

    // 0x1415f1a7e: mov r8, rdi
    r8 = v5995;

    // 0x1415f1a98: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5391;

    // 0x1415f1a9c: mov rsi, rcx
    rsi = v6270;

    // 0x1415f1aac: mov r10, rax
    r10 = v6282;

    // 0x1415f1ab7: mov rbx, rsi
    rbx = v6274;

    // 0x1415f1aba: sub rbx, r10
    rbx = v6298;

    // 0x1415f1ac4: mov r12, rbx
    r12 = v6300;

    // 0x1415f1ac7: sub r12, rdi
    r12 = v6320;

    // 0x1415f1ad6: sub rbx, rdi
    rbx = v6338;

    // 0x1415f1ad9: sub rbx, r12
    rbx = v6350;

    // 0x1415f1ae9: add r10, rcx
    r10 = v6270;

    // 0x1415f1aec: add r10, rdi
    r10 = v6376;

    // 0x1415f1aef: add r10, r12
    r10 = v6384;

    // 0x1415f1aff: mov r11, qword ptr [rbp - 0x78]
    r11 = v5442;

    // 0x1415f1b07: add rdi, rax
    rdi = v6402;

    // 0x1415f1b2b: imul rdi, qword ptr [rbp - 0x40]
    rdi = v6446;

    // 0x1415f1b30: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3402;

    // 0x1415f1b3a: mov r10, rcx
    r10 = v6468;

    // 0x1415f1b5e: add rax, rcx
    rax = v6498;

    // 0x1415f1b68: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3885;

    // 0x1415f1b6f: mov rax, qword ptr [rbp - 0xc8]
    rax = v4365;

    // 0x1415f1b94: imul rcx, r15
    rcx = t90;

    // 0x1415f1b98: mov rax, qword ptr [rbp - 0xe8]
    rax = v2846;

    // 0x1415f1b9f: add rcx, rax
    rcx = t91;

    // 0x1415f1ba2: lea r10, [rdx + rdi]
    r10 = v6529;

    // 0x1415f1bb6: mov r8, qword ptr [rbp - 0x50]
    r8 = v4716;

    // 0x1415f1bbe: mov rax, qword ptr [rbp - 0x90]
    rax = v4911;

    // 0x1415f1bc8: sub rax, rbx
    rax = v6599;

    // 0x1415f1bcb: mov r12, rax
    r12 = v6607;

    // 0x1415f1be5: mov r15, qword ptr [rbp - 0x10]
    r15 = v4838;

    // 0x1415f1bed: sub rsi, rbx
    rsi = v6635;

    // 0x1415f1bf0: sub rsi, rax
    rsi = v6649;

    // 0x1415f1c00: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5391;

    // 0x1415f1c07: add rdx, rdi
    rdx = v6677;

    // 0x1415f1c0a: add rdx, rbx
    rdx = v6685;

    // 0x1415f1c0d: add rdx, rax
    rdx = v6693;

    // 0x1415f1c21: add rax, r10
    rax = v6711;

    // 0x1415f1c24: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x1415f1c49: sub r13, r14
    r13 = v6163;

    // 0x1415f1c56: lea rdx, [rax + r13]
    rdx = t92;

    // 0x1415f1c5f: sub r13, rdx
    r13 = v6773;

    // 0x1415f1c6c: add rsi, r13
    rsi = t93;

    // 0x1415f1c73: sub r13, rsi
    r13 = v6789;

    // 0x1415f1c76: add rax, r13
    rax = t94;

    // 0x1415f1c7d: sub r13, rax
    r13 = v6811;

    // 0x1415f1c8a: add rdi, r13
    rdi = t95;

    // 0x1415f1c91: add rcx, r14
    rcx = v6563;

    // 0x1415f1c94: add rcx, rdx
    rcx = v6853;

    // 0x1415f1c97: add rcx, rsi
    rcx = v6861;

    // 0x1415f1c9a: add rcx, rax
    rcx = v6869;

    // 0x1415f1c9d: add rcx, rdi
    rcx = v6877;

    // 0x1415f1caa: add rax, rcx
    rax = t96;

    // 0x1415f1cad: add rax, qword ptr [rbp - 0x28]
    rax = t97;

    // 0x1415f1cb8: pop rbp
    rbp = v2057;

    // 0x1403f2404: mov rsp, r12
    rsp = v6731;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5913;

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
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5978;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6138;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6222;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6937;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6937;

    // 0x140016112: imul r9, r8
    r9 = t98;

    // 0x140016116: mov r10, r9
    r10 = v7053;

    // 0x140016119: shr r10, 0x20
    r10 = t99;

    // 0x14001611d: mov rcx, r9
    rcx = v7053;

    // 0x140016120: shr rcx, 0x3c
    rcx = t100;

    // 0x140016124: shr r10, cl
    r10 = t101;

    // 0x140016127: xor r10, r9
    r10 = t102;

    // 0x14001612a: imul r10, r8
    r10 = t103;

    // 0x14001612e: xor r10, rax
    r10 = t104;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t105;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t106;

    // 0x140016155: xor rcx, rax
    rcx = t107;

    // 0x140016158: xor rcx, rdx
    rcx = t108;

    // 0x140016165: imul rax, r10
    rax = t109;

    // 0x140016170: sub rdx, rax
    rdx = t110;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t111;
    *(uint8_t*)0x7fff001fee4e = t112;
    *(uint8_t*)0x7fff001fee4d = t113;
    *(uint8_t*)0x7fff001fee4c = t114;
    *(uint8_t*)0x7fff001fee4b = t115;
    *(uint8_t*)0x7fff001fee4a = t116;
    *(uint8_t*)0x7fff001fee49 = t117;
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
    *(uint8_t*)0x7fff001fee77 = t118;
    *(uint8_t*)0x7fff001fee76 = t119;
    *(uint8_t*)0x7fff001fee75 = t120;
    *(uint8_t*)0x7fff001fee74 = t121;
    *(uint8_t*)0x7fff001fee73 = t122;
    *(uint8_t*)0x7fff001fee72 = t123;
    *(uint8_t*)0x7fff001fee71 = t124;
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
    *(uint8_t*)0x7fff001fee97 = t125;
    *(uint8_t*)0x7fff001fee96 = t126;
    *(uint8_t*)0x7fff001fee95 = t127;
    *(uint8_t*)0x7fff001fee94 = t128;
    *(uint8_t*)0x7fff001fee93 = t129;
    *(uint8_t*)0x7fff001fee92 = t130;
    *(uint8_t*)0x7fff001fee91 = t131;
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
    *(uint8_t*)0x7fff001feecf = t132;
    *(uint8_t*)0x7fff001feece = t133;
    *(uint8_t*)0x7fff001feecd = t134;
    *(uint8_t*)0x7fff001feecc = t135;
    *(uint8_t*)0x7fff001feecb = t136;
    *(uint8_t*)0x7fff001feeca = t137;
    *(uint8_t*)0x7fff001feec9 = t138;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t139;
    *(uint8_t*)0x7fff001fee26 = t140;
    *(uint8_t*)0x7fff001fee25 = t141;
    *(uint8_t*)0x7fff001fee24 = t142;
    *(uint8_t*)0x7fff001fee23 = t143;
    *(uint8_t*)0x7fff001fee22 = t144;
    *(uint8_t*)0x7fff001fee21 = t145;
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
    *(uint8_t*)0x7fff001fef2f = t146;
    *(uint8_t*)0x7fff001fef2e = t147;
    *(uint8_t*)0x7fff001fef2d = t148;
    *(uint8_t*)0x7fff001fef2c = t149;
    *(uint8_t*)0x7fff001fef2b = t150;
    *(uint8_t*)0x7fff001fef2a = t151;
    *(uint8_t*)0x7fff001fef29 = t152;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t153;
    *(uint8_t*)0x7fff001fef3e = t154;
    *(uint8_t*)0x7fff001fef3d = t155;
    *(uint8_t*)0x7fff001fef3c = t156;
    *(uint8_t*)0x7fff001fef3b = t157;
    *(uint8_t*)0x7fff001fef3a = t158;
    *(uint8_t*)0x7fff001fef39 = t159;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t160;
    *(uint8_t*)0x7fff001fef46 = t161;
    *(uint8_t*)0x7fff001fef45 = t162;
    *(uint8_t*)0x7fff001fef44 = t163;
    *(uint8_t*)0x7fff001fef43 = t164;
    *(uint8_t*)0x7fff001fef42 = t165;
    *(uint8_t*)0x7fff001fef41 = t166;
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
    *(uint8_t*)0x7fff001fef67 = t167;
    *(uint8_t*)0x7fff001fef66 = t168;
    *(uint8_t*)0x7fff001fef65 = t169;
    *(uint8_t*)0x7fff001fef64 = t170;
    *(uint8_t*)0x7fff001fef63 = t171;
    *(uint8_t*)0x7fff001fef62 = t172;
    *(uint8_t*)0x7fff001fef61 = t173;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t174;
    *(uint8_t*)0x7fff001fef96 = t175;
    *(uint8_t*)0x7fff001fef95 = t176;
    *(uint8_t*)0x7fff001fef94 = t177;
    *(uint8_t*)0x7fff001fef93 = t178;
    *(uint8_t*)0x7fff001fef92 = t179;
    *(uint8_t*)0x7fff001fef91 = t180;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t181;
    *(uint8_t*)0x7fff001fef9e = t182;
    *(uint8_t*)0x7fff001fef9d = t183;
    *(uint8_t*)0x7fff001fef9c = t184;
    *(uint8_t*)0x7fff001fef9b = t185;
    *(uint8_t*)0x7fff001fef9a = t186;
    *(uint8_t*)0x7fff001fef99 = t187;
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
    *(uint8_t*)0x7fff001fefb7 = t188;
    *(uint8_t*)0x7fff001fefb6 = t189;
    *(uint8_t*)0x7fff001fefb5 = t190;
    *(uint8_t*)0x7fff001fefb4 = t191;
    *(uint8_t*)0x7fff001fefb3 = t192;
    *(uint8_t*)0x7fff001fefb2 = t193;
    *(uint8_t*)0x7fff001fefb1 = t194;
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

    // 0x1403e2ad3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141765987: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141765995: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1417659a7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1417659b9: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1417659ce: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1415f0f82: push rbp
    *(uint8_t*)0x7fff001fee37 = t167;
    *(uint8_t*)0x7fff001fee36 = t168;
    *(uint8_t*)0x7fff001fee35 = t169;
    *(uint8_t*)0x7fff001fee34 = t170;
    *(uint8_t*)0x7fff001fee33 = t171;
    *(uint8_t*)0x7fff001fee32 = t172;
    *(uint8_t*)0x7fff001fee31 = t173;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415f0f9d: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2833;

    // 0x1415f0fac: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2846;

    // 0x1415f0fd2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf9e87bd4e58168ab;

    // 0x1415f0fd5: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1415f0fe5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf9e87bd4e58168ac;

    // 0x1415f0fec: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2901;

    // 0x1415f1011: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2946;

    // 0x1415f1032: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2984;

    // 0x1415f1060: mov ecx, edx
    *(bytes<0>*)<sym> = t195;

    // 0x1415f108e: mov ecx, edx
    *(bytes<0>*)<sym> = t196;

    // 0x1415f10c4: mov ecx, edx
    *(bytes<0>*)<sym> = t197;

    // 0x1415f10ed: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t198;
    *(uint8_t*)0x7fff001fedfe = t199;
    *(uint8_t*)0x7fff001fedfd = t200;
    *(uint8_t*)0x7fff001fedfc = t201;
    *(uint8_t*)0x7fff001fedfb = t202;
    *(uint8_t*)0x7fff001fedfa = t203;
    *(uint8_t*)0x7fff001fedf9 = t204;
    *(uint64_t*)0x7fff001fedf8 = v3076;

    // 0x1415f1107: mov ecx, edx
    *(bytes<0>*)<sym> = t205;

    // 0x1415f115b: mov ecx, edx
    *(bytes<0>*)<sym> = t206;

    // 0x1415f1176: cmp r11, rax
    *(bytes<0>*)<sym> = t207;

    // 0x1415f11b6: and r9d, ebx
    *(bytes<0>*)<sym> = t208;

    // 0x1415f11bc: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t209;
    *(uint8_t*)0x7fff001fed5e = t210;
    *(uint8_t*)0x7fff001fed5d = t211;
    *(uint8_t*)0x7fff001fed5c = t212;
    *(uint8_t*)0x7fff001fed5b = t213;
    *(uint8_t*)0x7fff001fed5a = t214;
    *(uint8_t*)0x7fff001fed59 = t215;
    *(uint64_t*)0x7fff001fed58 = v3465;

    // 0x1415f124c: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x76;
    *(uint8_t*)0x7fff001fedde = 0xbd;
    *(uint8_t*)0x7fff001feddd = 0xe7;
    *(uint8_t*)0x7fff001feddc = 0x8a;
    *(uint8_t*)0x7fff001feddb = 0x7b;
    *(uint8_t*)0x7fff001fedda = 0x6e;
    *(uint8_t*)0x7fff001fedd9 = 0x5b;
    *(uint64_t*)0x7fff001fedd8 = v2859;

    // 0x1415f1256: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x92;

    // 0x1415f1263: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3670;

    // 0x1415f1288: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xaf;
    *(uint8_t*)0x7fff001fedd6 = 0x4a;
    *(uint8_t*)0x7fff001fedd5 = 0x50;
    *(uint8_t*)0x7fff001fedd4 = 0x84;
    *(uint8_t*)0x7fff001fedd3 = 0xab;
    *(uint8_t*)0x7fff001fedd2 = 0xe9;
    *(uint8_t*)0x7fff001fedd1 = 0x97;
    *(uint64_t*)0x7fff001fedd0 = v3402;

    // 0x1415f12c3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5d20d6e6bee0a317;

    // 0x1415f12f7: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3856;

    // 0x1415f1308: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xf1;
    *(uint8_t*)0x7fff001fed66 = 0xb5;
    *(uint8_t*)0x7fff001fed65 = 0xb1;
    *(uint8_t*)0x7fff001fed64 = 0x43;
    *(uint8_t*)0x7fff001fed63 = 0x9;
    *(uint8_t*)0x7fff001fed62 = 0x56;
    *(uint8_t*)0x7fff001fed61 = 0xec;
    *(uint64_t*)0x7fff001fed60 = v3885;

    // 0x1415f134b: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1415f13a5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x8d;
    *(uint8_t*)0x7fff001fed7e = 0xee;
    *(uint8_t*)0x7fff001fed7d = 0x71;
    *(uint8_t*)0x7fff001fed7c = 0xf7;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xa3;
    *(uint8_t*)0x7fff001fed79 = 0x9d;
    *(uint64_t*)0x7fff001fed78 = v4065;

    // 0x1415f13eb: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xca;
    *(uint8_t*)0x7fff001fed86 = 0x16;
    *(uint8_t*)0x7fff001fed85 = 0xf0;
    *(uint8_t*)0x7fff001fed84 = 0x4b;
    *(uint8_t*)0x7fff001fed83 = 0x9f;
    *(uint8_t*)0x7fff001fed82 = 0xb6;
    *(uint8_t*)0x7fff001fed81 = 0xa0;
    *(uint64_t*)0x7fff001fed80 = v4149;

    // 0x1415f140f: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3927;

    // 0x1415f144b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xeb;
    *(uint8_t*)0x7fff001fed8e = 0xac;
    *(uint8_t*)0x7fff001fed8d = 0x3c;
    *(uint8_t*)0x7fff001fed8c = 0xa0;
    *(uint8_t*)0x7fff001fed8b = 0xa2;
    *(uint8_t*)0x7fff001fed8a = 0x7e;
    *(uint8_t*)0x7fff001fed89 = 0x3a;
    *(uint64_t*)0x7fff001fed88 = v4266;

    // 0x1415f1462: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4290;

    // 0x1415f1498: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x6f;
    *(uint8_t*)0x7fff001fed6e = 0x20;
    *(uint8_t*)0x7fff001fed6d = 0xcc;
    *(uint8_t*)0x7fff001fed6c = 0x66;
    *(uint8_t*)0x7fff001fed6b = 0xf;
    *(uint8_t*)0x7fff001fed6a = 0xee;
    *(uint8_t*)0x7fff001fed69 = 0x8e;
    *(uint64_t*)0x7fff001fed68 = v4365;

    // 0x1415f14c7: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbbdbf231f3f0f1d7;

    // 0x1415f14ca: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1415f14d8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbbdbf231f3f0f1d8;

    // 0x1415f15b4: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t216;
    *(uint8_t*)0x7fff001fee0e = t217;
    *(uint8_t*)0x7fff001fee0d = t218;
    *(uint8_t*)0x7fff001fee0c = t219;
    *(uint8_t*)0x7fff001fee0b = t220;
    *(uint8_t*)0x7fff001fee0a = t221;
    *(uint8_t*)0x7fff001fee09 = t222;
    *(uint64_t*)0x7fff001fee08 = v4383;

    // 0x1415f15bc: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4411;

    // 0x1415f15d1: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4716;

    // 0x1415f15ea: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xcb;
    *(uint8_t*)0x7fff001fed76 = 0x1b;
    *(uint8_t*)0x7fff001fed75 = 0x3c;
    *(uint8_t*)0x7fff001fed74 = 0xa9;
    *(uint8_t*)0x7fff001fed73 = 0x84;
    *(uint8_t*)0x7fff001fed72 = 0x1e;
    *(uint8_t*)0x7fff001fed71 = 0x5c;
    *(uint64_t*)0x7fff001fed70 = v4451;

    // 0x1415f1626: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1a3fbeeab54534be;

    // 0x1415f163a: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4838;

    // 0x1415f1670: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x21;
    *(uint8_t*)0x7fff001feda6 = 0x10;
    *(uint8_t*)0x7fff001feda5 = 0x61;
    *(uint8_t*)0x7fff001feda4 = 0x2e;
    *(uint8_t*)0x7fff001feda3 = 0xfd;
    *(uint8_t*)0x7fff001feda2 = 0x1;
    *(uint8_t*)0x7fff001feda1 = 0x41;
    *(uint64_t*)0x7fff001feda0 = v4911;

    // 0x1415f178f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4e50dd9d370e1beb;

    // 0x1415f17cb: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x96;
    *(uint8_t*)0x7fff001fee06 = 0x5d;
    *(uint8_t*)0x7fff001fee05 = 0x78;
    *(uint8_t*)0x7fff001fee04 = 0x57;
    *(uint8_t*)0x7fff001fee03 = 0xfc;
    *(uint8_t*)0x7fff001fee02 = 0xa8;
    *(uint8_t*)0x7fff001fee01 = 0xf6;
    *(uint64_t*)0x7fff001fee00 = v5327;

    // 0x1415f17f4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xa5;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0xea;
    *(uint8_t*)0x7fff001fee1c = 0x8;
    *(uint8_t*)0x7fff001fee1b = 0x93;
    *(uint8_t*)0x7fff001fee1a = 0x54;
    *(uint8_t*)0x7fff001fee19 = 0x83;
    *(uint64_t*)0x7fff001fee18 = v5391;

    // 0x1415f1818: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t223;
    *(uint8_t*)0x7fff001fee0e = t224;
    *(uint8_t*)0x7fff001fee0d = t225;
    *(uint8_t*)0x7fff001fee0c = t226;
    *(uint8_t*)0x7fff001fee0b = t227;
    *(uint8_t*)0x7fff001fee0a = t228;
    *(uint8_t*)0x7fff001fee09 = t229;
    *(uint64_t*)0x7fff001fee08 = v5444;

    // 0x1415f1861: and eax, 0x7170f3
    *(bytes<0>*)<sym> = t230;

    // 0x1415f1866: cmp rsi, r11
    *(bytes<0>*)<sym> = t231;

    // 0x1415f1869: adc ecx, 0
    *(bytes<0>*)<sym> = t232;

    // 0x1415f186f: cmp rsi, rdi
    *(bytes<0>*)<sym> = t233;

    // 0x1415f1872: sbb ecx, eax
    *(bytes<0>*)<sym> = t234;

    // 0x1415f1886: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t235;
    *(uint8_t*)0x7fff001fedfe = t236;
    *(uint8_t*)0x7fff001fedfd = t237;
    *(uint8_t*)0x7fff001fedfc = t238;
    *(uint8_t*)0x7fff001fedfb = t239;
    *(uint8_t*)0x7fff001fedfa = t240;
    *(uint8_t*)0x7fff001fedf9 = t241;
    *(uint64_t*)0x7fff001fedf8 = v5589;

    // 0x1415f1891: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t242;
    *(uint8_t*)0x7fff001fedae = t243;
    *(uint8_t*)0x7fff001fedad = t244;
    *(uint8_t*)0x7fff001fedac = t245;
    *(uint8_t*)0x7fff001fedab = t246;
    *(uint8_t*)0x7fff001fedaa = t247;
    *(uint8_t*)0x7fff001feda9 = t248;
    *(uint64_t*)0x7fff001feda8 = v5602;

    // 0x1415f18b1: mov qword ptr [r11 + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5621;

    // 0x1415f18b5: add ecx, 0x78b879
    *(bytes<0>*)<sym> = t249;

    // 0x1415f18d3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5669;

    // 0x1415f18e2: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x8;
    *(uint8_t*)0x7fff001fedb6 = 0x18;
    *(uint8_t*)0x7fff001fedb5 = 0x5b;
    *(uint8_t*)0x7fff001fedb4 = 0xa;
    *(uint8_t*)0x7fff001fedb3 = 0x16;
    *(uint8_t*)0x7fff001fedb2 = 0x6e;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v5615;

    // 0x1415f1904: cmp rbx, r12
    *(bytes<0>*)<sym> = 0x166eee24;

    // 0x1415f190a: cmp rbx, r13
    *(bytes<0>*)<sym> = 0x166fffff;

    // 0x1415f1942: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5442;

    // 0x1415f197d: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5949;

    // 0x1415f19db: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t250;
    *(uint8_t*)0x7fff001fee46 = t251;
    *(uint8_t*)0x7fff001fee45 = t252;
    *(uint8_t*)0x7fff001fee44 = t253;
    *(uint8_t*)0x7fff001fee43 = t254;
    *(uint8_t*)0x7fff001fee42 = t255;
    *(uint8_t*)0x7fff001fee41 = t256;
    *(uint64_t*)0x7fff001fee40 = v6053;

    // 0x1415f19de: mov qword ptr [r9 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
    *(uint64_t*)0x7fff001fee48 = v5913;

    // 0x1415f19e2: mov qword ptr [r9 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v5978;

    // 0x1415f1a17: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6138;

    // 0x1415f1a6d: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t271;
    *(uint8_t*)0x7fff001fefb6 = t272;
    *(uint8_t*)0x7fff001fefb5 = t273;
    *(uint8_t*)0x7fff001fefb4 = t274;
    *(uint8_t*)0x7fff001fefb3 = t275;
    *(uint8_t*)0x7fff001fefb2 = t276;
    *(uint8_t*)0x7fff001fefb1 = t277;
    *(uint64_t*)0x7fff001fefb0 = v6222;

    // 0x1415f1b0a: mov qword ptr [rdx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xd3;
    *(uint8_t*)0x7fff001fefde = 0x93;
    *(uint8_t*)0x7fff001fefdd = 0x3f;
    *(uint8_t*)0x7fff001fefdc = 0x9a;
    *(uint8_t*)0x7fff001fefdb = 0x95;
    *(uint8_t*)0x7fff001fefda = 0xad;
    *(uint8_t*)0x7fff001fefd9 = 0x4c;
    *(uint64_t*)0x7fff001fefd8 = v6416;

    // 0x1415f1b61: mov qword ptr [rdx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x20;
    *(uint8_t*)0x7fff001fefe6 = 0xd4;
    *(uint8_t*)0x7fff001fefe5 = 0x3a;
    *(uint8_t*)0x7fff001fefe4 = 0x74;
    *(uint8_t*)0x7fff001fefe3 = 0xdc;
    *(uint8_t*)0x7fff001fefe2 = 0xc7;
    *(uint8_t*)0x7fff001fefe1 = 0xcb;
    *(uint64_t*)0x7fff001fefe0 = v6510;

    // 0x1415f1c28: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6723;

    // 0x1415f1c41: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6754;

    // 0x1403f2407: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1403f240c;

    // 0x1403f2414: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1403f2418;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t278;
    *(uint8_t*)0x7fff001feff6 = t279;
    *(uint8_t*)0x7fff001feff5 = t280;
    *(uint8_t*)0x7fff001feff4 = t281;
    *(uint8_t*)0x7fff001feff3 = t282;
    *(uint8_t*)0x7fff001feff2 = t283;
    *(uint8_t*)0x7fff001feff1 = t284;
    *(uint64_t*)0x7fff001feff0 = v6957;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t285;
    *(uint8_t*)0x7fff001fefee = t286;
    *(uint8_t*)0x7fff001fefed = t287;
    *(uint8_t*)0x7fff001fefec = t288;
    *(uint8_t*)0x7fff001fefeb = t289;
    *(uint8_t*)0x7fff001fefea = t290;
    *(uint8_t*)0x7fff001fefe9 = t291;
    *(uint64_t*)0x7fff001fefe8 = v6987;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xd8c4ef812ce85bac: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t292;
    *(uint8_t*)0xe975efdd1c8f1a34 = t292;

    // 0xd8c4ef812ce85bae: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t293;
    *(uint8_t*)0xe975efdd1c8f1a34 = t293;

    // 0xd8c4ef812ce85bb0: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t294;
    *(uint8_t*)0xe975efdd1c8f1a34 = t294;

    // 0xd8c4ef812ce85bb2: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t295;
    *(uint8_t*)0xe975efdd1c8f1a34 = t295;

    // 0xd8c4ef812ce85bb4: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t296;
    *(uint8_t*)0xe975efdd1c8f1a34 = t296;

    // 0xd8c4ef812ce85bb6: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t297;
    *(uint8_t*)0xe975efdd1c8f1a34 = t297;

    // 0xd8c4ef812ce85bb8: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t298;
    *(uint8_t*)0xe975efdd1c8f1a34 = t298;

    // 0xd8c4ef812ce85bba: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t299;
    *(uint8_t*)0xe975efdd1c8f1a34 = t299;

    // 0xd8c4ef812ce85bbc: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t300;
    *(uint8_t*)0xe975efdd1c8f1a34 = t300;

    // 0xd8c4ef812ce85bbe: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t301;
    *(uint8_t*)0xe975efdd1c8f1a34 = t301;

    // 0xd8c4ef812ce85bc0: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t302;
    *(uint8_t*)0xe975efdd1c8f1a34 = t302;

    // 0xd8c4ef812ce85bc2: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t303;
    *(uint8_t*)0xe975efdd1c8f1a34 = t303;

    // 0xd8c4ef812ce85bc4: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t304;
    *(uint8_t*)0xe975efdd1c8f1a34 = t304;

    // 0xd8c4ef812ce85bc6: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t305;
    *(uint8_t*)0xe975efdd1c8f1a34 = t305;

    // 0xd8c4ef812ce85bc8: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t306;
    *(uint8_t*)0xe975efdd1c8f1a34 = t306;

    // 0xd8c4ef812ce85bca: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t307;
    *(uint8_t*)0xe975efdd1c8f1a34 = t307;

    // 0xd8c4ef812ce85bcc: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t308;
    *(uint8_t*)0xe975efdd1c8f1a34 = t308;

    // 0xd8c4ef812ce85bce: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t309;
    *(uint8_t*)0xe975efdd1c8f1a34 = t309;

    // 0xd8c4ef812ce85bd0: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t310;
    *(uint8_t*)0xe975efdd1c8f1a34 = t310;

    // 0xd8c4ef812ce85bd2: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t311;
    *(uint8_t*)0xe975efdd1c8f1a34 = t311;

    // 0xd8c4ef812ce85bd4: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t312;
    *(uint8_t*)0xe975efdd1c8f1a34 = t312;

    // 0xd8c4ef812ce85bd6: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t313;
    *(uint8_t*)0xe975efdd1c8f1a34 = t313;

    // 0xd8c4ef812ce85bd8: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t314;
    *(uint8_t*)0xe975efdd1c8f1a34 = t314;

    // 0xd8c4ef812ce85bda: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t315;
    *(uint8_t*)0xe975efdd1c8f1a34 = t315;

    // 0xd8c4ef812ce85bdc: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t316;
    *(uint8_t*)0xe975efdd1c8f1a34 = t316;

    // 0xd8c4ef812ce85bde: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t317;
    *(uint8_t*)0xe975efdd1c8f1a34 = t317;

    // 0xd8c4ef812ce85be0: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t318;
    *(uint8_t*)0xe975efdd1c8f1a34 = t318;

    // 0xd8c4ef812ce85be2: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t319;
    *(uint8_t*)0xe975efdd1c8f1a34 = t319;

    // 0xd8c4ef812ce85be4: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t320;
    *(uint8_t*)0xe975efdd1c8f1a34 = t320;

    // 0xd8c4ef812ce85be6: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t321;
    *(uint8_t*)0xe975efdd1c8f1a34 = t321;

    // 0xd8c4ef812ce85be8: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t322;
    *(uint8_t*)0xe975efdd1c8f1a34 = t322;

    // 0xd8c4ef812ce85bea: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t323;
    *(uint8_t*)0xe975efdd1c8f1a34 = t323;

    // 0xd8c4ef812ce85bec: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t324;
    *(uint8_t*)0xe975efdd1c8f1a34 = t324;

    // 0xd8c4ef812ce85bee: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t325;
    *(uint8_t*)0xe975efdd1c8f1a34 = t325;

    // 0xd8c4ef812ce85bf0: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t326;
    *(uint8_t*)0xe975efdd1c8f1a34 = t326;

    // 0xd8c4ef812ce85bf2: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t327;
    *(uint8_t*)0xe975efdd1c8f1a34 = t327;

    // 0xd8c4ef812ce85bf4: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t328;
    *(uint8_t*)0xe975efdd1c8f1a34 = t328;

    // 0xd8c4ef812ce85bf6: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t329;
    *(uint8_t*)0xe975efdd1c8f1a34 = t329;

    // 0xd8c4ef812ce85bf8: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t330;
    *(uint8_t*)0xe975efdd1c8f1a34 = t330;

    // 0xd8c4ef812ce85bfa: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t331;
    *(uint8_t*)0xe975efdd1c8f1a34 = t331;

    // 0xd8c4ef812ce85bfc: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t332;
    *(uint8_t*)0xe975efdd1c8f1a34 = t332;

    // 0xd8c4ef812ce85bfe: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t333;
    *(uint8_t*)0xe975efdd1c8f1a34 = t333;

    // 0xd8c4ef812ce85c00: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t334;
    *(uint8_t*)0xe975efdd1c8f1a34 = t334;
```
