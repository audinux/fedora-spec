# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-kidfm.webp

Name: fm1-kidfm
Version: 1.0
Release: 1%{?dist}
Summary: A groovebox a child can use, built on SLOOP: four tracks on four buttons, one-press loop recording, keys locked to a scale, MAGIC patterns, a step grid, hold-a-key JAM effects, and KEEP, which turns what was just played into the loop. The full SLOOP stays behind a grown-up lock.
License: GPL-3.0
URL: https://github.com/bgfraser/kidfm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kidfm-1.0.fwsc

%description
A groovebox a child can use, built on SLOOP: four tracks on four buttons, one-press loop recording, keys locked to a scale, MAGIC patterns, a step grid, hold-a-key JAM effects, and KEEP, which turns what was just played into the loop. The full SLOOP stays behind a grown-up lock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Thu Dec 31 2026-1