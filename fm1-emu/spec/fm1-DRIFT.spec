# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer

Name: fm1-DRIFT
Version: 1.1.1
Release: 1%{?dist}
Summary: An ambient instrument for live sessions: warm synths, spacious pads and delicate plucks over a generative Euclidean sequencer on one track, with delays and reverbs from spring to shimmer. Built on Felucca.
License: GPL-3.0
URL: https://github.com/FBNFRTG/drift-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/drift-1.1.1.fwsc

%description
An ambient instrument for live sessions: warm synths, spacious pads and delicate plucks over a generative Euclidean sequencer on one track, with delays and reverbs from spring to shimmer. Built on Felucca.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.1-1
- update to Sat Dec 19 2026-1