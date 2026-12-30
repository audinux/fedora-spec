# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PaperLagoon.webp

Name: fm1-PaperLagoon
Version: 1.2
Release: 1%{?dist}
Summary: A generative ambient firmware. FM voices through a tape echo and a plate play by themselves in seven worlds that exist nowhere. You steer from outside: a key offers something to a hidden state, the knobs change the weather, and the music answers slowly.
License: GPL-3.0
URL: https://github.com/hacha/paperlagoon
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/paperlagoon-1.2.fwsc

%description
A generative ambient firmware. FM voices through a tape echo and a plate play by themselves in seven worlds that exist nowhere. You steer from outside: a key offers something to a hidden state, the knobs change the weather, and the music answers slowly.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2-1
- update to Wed Dec 30 2026-1