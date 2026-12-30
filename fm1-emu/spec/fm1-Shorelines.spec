# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Shorelines.webp

Name: fm1-Shorelines
Version: 1.0.1
Release: 1%{?dist}
Summary: Generative ambient music for a shore and its rock pools. Pads, bells and a deep bass play themselves while curlews call over the waves, wind crosses the shore, and drips and a stream fill the pools. No beat. Ten channels of USB audio stems and MIDI out for the studio.
License: GPL-3.0
URL: https://github.com/MisterRaw/shorelines
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/shorelines-1.0.1.fwsc

%description
Generative ambient music for a shore and its rock pools. Pads, bells and a deep bass play themselves while curlews call over the waves, wind crosses the shore, and drips and a stream fill the pools. No beat. Ten channels of USB audio stems and MIDI out for the studio.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1