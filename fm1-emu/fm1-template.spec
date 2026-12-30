# Status: active
# Tag: Firmware, <CATEGORY>
# Type: FM1
# Category: Synthesizer
# Screenshot: <IMAGE>

Name: fm1-<NAME>
Version: <VERSION>
Release: <RELEASE>%{?dist}
Summary: <DESCRIPTION>
License: <LICENSE>
URL: <URL>
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: <FIRMWARE>

%description
<DESCRIPTION>

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* <DATE> Yann Collette <ycollette.nospam@free.fr> - <VERSION>-<RELEASE>
- update to <DATE>-1
